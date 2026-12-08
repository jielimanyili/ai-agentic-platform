# Architecture — AI Agentic Platform

## 1. Overview
A single-turn RAG + LLM-observability platform, exposed over HTTP. A user asks a compliance
question; the system retrieves the most relevant chunks from an embedded vector store, generates a
grounded answer with citations via `gpt-4o-mini`, and reports token usage + latency on every request.

## 2. Goals / Non-goals
**Goals**
- Demonstrate a textbook RAG pipeline: chunk → embed → store → retrieve → re-rank → answer.
- Demonstrate LLM observability: structured JSON logs, token tracking, retry/backoff, latency.
- Run on a free host (Render) with a live URL, re-ingesting the corpus on startup.

**Non-goals**
- Not multi-agent orchestration, tool use, or memory (single-turn loop only).
- Not auth, multi-tenancy, or persistent vector storage (see ADR-001).
- Not a production-scale deployment (see §7).

## 3. Component diagram
```mermaid
flowchart LR
    UI["Client (Next.js, later)"] -->|"POST /query"| API["FastAPI — app.main"]
    API --> AG["LangGraph agent"]
    AG --> RET["retrieve node"]
    AG --> GEN["generate node"]
    RET --> EMB["OpenAI embeddings"]
    RET --> STORE[("Chroma — in-memory")]
    RET --> RANK["cosine similarity + re-rank"]
    GEN --> LLM["OpenAI gpt-4o-mini"]
    OBS["structlog · tokens · backoff"] -.-> AG
    CORPUS["seed/corpus/*.md"] -->|"startup ingest"| INGEST["seed/ingest.py"]
    INGEST --> STORE
```

## 4. Components
- **FastAPI (`app/main.py`)** — HTTP entrypoint: `POST /query`, `GET /health`; CORS; lifespan ingest.
- **LangGraph agent (`app/agent/graph.py`)** — the `retrieve → generate` loop.
- **Chunker (`app/rag/chunker.py`)** — overlapping word-based chunking (200 words / 50 overlap).
- **Embedder (`app/rag/embedder.py`)** — batched OpenAI `text-embedding-3-small` calls.
- **Store (`app/rag/store.py`)** — Chroma embedded collection, in-memory.
- **Retriever (`app/rag/retriever.py`)** — cosine similarity over candidate chunks.
- **Re-ranker (`app/rag/reranker.py`)** — baseline score-sort (see ADR-002).
- **Observability (`app/observability/`)** — structlog JSON logs, token tracker, exponential backoff + jitter.

## 5. Data model
**Chroma collection `compliance`** (in-memory)

| Field | Type | Example |
|---|---|---|
| id | str (chunk id) | `ccpa:3` |
| document | str (chunk text) | `"A for-profit business …"` |
| embedding | float[] (1536-d) | `[0.012, -0.031, …]` |
| metadata.source | str | `ccpa` |
| metadata.chunk_index | int | `3` |

**API** — `QueryRequest { question }` → `QueryResponse { answer, citations[], tokens{}, latency_ms }`.

## 6. Key decisions
- ADR-001 — in-memory Chroma, re-ingest on startup.
- ADR-002 — cosine-similarity baseline re-ranking (no cross-encoder).
- ADR-003 — state-compliance corpus as the demo domain.
- Workspace ADR-011 (`resume/docs/adr-011-python-agentic-platform.md`) — why this platform exists.

## 7. Honesty boundary
This is a **learning/demo build**, not an operated production system. "Deployed" (Render free tier)
≠ "operated at scale." It proves competence in the Python AI stack and the RAG + observability
primitives — not deep Python expertise, and not a multi-agent production platform. The word
"agentic" describes the roadmap; the current loop is single-turn.

## 8. Future work
- Cross-encoder re-ranking (see ADR-002).
- Multi-turn agent loop + tool use.
- Eval harness (golden set + faithfulness/relevance metrics).
- Next.js frontend (chat → `/query`).
