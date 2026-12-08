"""FastAPI entrypoint: exposes the RAG agent as an HTTP API."""

from __future__ import annotations

import time
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.agent.graph import agent
from app.config import settings
from app.observability.logger import logger
from app.schemas import Citation, QueryRequest, QueryResponse
from app.seed.ingest import ingest_corpus


@asynccontextmanager
async def lifespan(app: FastAPI):
    if not settings.openai_api_key:
        raise RuntimeError(
            "OPENAI_API_KEY is not set. Copy .env.example to .env, add your key, then restart."
        )
    n = ingest_corpus()
    logger.info("startup_complete", chunks=n)
    yield


app = FastAPI(title="AI Agentic Platform", version="0.1.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # demo; tighten for production
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/query", response_model=QueryResponse)
def query(req: QueryRequest) -> QueryResponse:
    start = time.perf_counter()
    result = agent.invoke({"question": req.question})
    latency_ms = int((time.perf_counter() - start) * 1000)

    citations = [
        Citation(
            chunk_id=c["id"],
            source=c["source"],
            text=c["text"],
            score=c["score"],
        )
        for c in result.get("retrieved", [])
    ]

    logger.info(
        "query_completed",
        question=req.question,
        latency_ms=latency_ms,
        tokens=result.get("tokens"),
    )

    return QueryResponse(
        answer=result["answer"],
        citations=citations,
        tokens=result.get("tokens", {}),
        latency_ms=latency_ms,
    )
