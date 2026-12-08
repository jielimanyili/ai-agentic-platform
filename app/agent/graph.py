"""LangGraph agent: retrieve -> generate (a single-turn RAG loop)."""

from __future__ import annotations

from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from app.config import settings
from app.observability.backoff import llm_retry
from app.observability.logger import logger
from app.rag.embedder import embed_texts, get_client
from app.rag.reranker import rerank
from app.rag.retriever import retrieve


class RAGState(TypedDict, total=False):
    question: str
    retrieved: list[dict]
    answer: str
    tokens: dict


_SYSTEM_PROMPT = (
    "You are a compliance knowledge assistant. Answer the user's question using ONLY the "
    "provided source chunks. Cite each chunk you use as [n], referring to its number. If the "
    "chunks do not contain the answer, say you do not have enough information — do not guess."
)


def _retrieve_node(state: RAGState) -> dict:
    question = state["question"]
    query_embedding = embed_texts([question])[0]
    candidates = retrieve(query_embedding, top_k=settings.top_k)
    retrieved = rerank(candidates)
    logger.info("retrieved", question=question, num_chunks=len(retrieved))
    return {"retrieved": retrieved}


@llm_retry
def _generate(question: str, context: str) -> tuple[str, dict]:
    client = get_client()
    resp = client.chat.completions.create(
        model=settings.llm_model,
        temperature=0,
        messages=[
            {"role": "system", "content": _SYSTEM_PROMPT},
            {"role": "user", "content": f"Question: {question}\n\nSources:\n{context}"},
        ],
    )
    answer = resp.choices[0].message.content or ""
    usage = resp.usage
    tokens = {
        "model": settings.llm_model,
        "input_tokens": usage.prompt_tokens if usage else 0,
        "output_tokens": usage.completion_tokens if usage else 0,
        "total_tokens": usage.total_tokens if usage else 0,
    }
    return answer, tokens


def _generate_node(state: RAGState) -> dict:
    context = "\n\n".join(
        f"[{i + 1}] ({c['source']}) {c['text']}" for i, c in enumerate(state["retrieved"])
    )
    answer, tokens = _generate(state["question"], context)
    logger.info("generated", question=state["question"], tokens=tokens)
    return {"answer": answer, "tokens": tokens}


def build_graph():
    graph = StateGraph(RAGState)
    graph.add_node("retrieve", _retrieve_node)
    graph.add_node("generate", _generate_node)
    graph.add_edge(START, "retrieve")
    graph.add_edge("retrieve", "generate")
    graph.add_edge("generate", END)
    return graph.compile()


agent = build_graph()
