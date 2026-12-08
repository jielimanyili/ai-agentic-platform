"""Request/response models for the FastAPI endpoints."""

from __future__ import annotations

from pydantic import BaseModel, Field


class QueryRequest(BaseModel):
    question: str = Field(..., min_length=3, description="The compliance question to answer.")


class Citation(BaseModel):
    chunk_id: str
    source: str
    text: str
    score: float


class QueryResponse(BaseModel):
    answer: str
    citations: list[Citation]
    tokens: dict[str, int | str]
    latency_ms: int
