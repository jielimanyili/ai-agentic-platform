"""OpenAI embeddings wrapper with batching."""

from __future__ import annotations

from openai import OpenAI

from app.config import settings

_client: OpenAI | None = None


def get_client() -> OpenAI:
    """Return a shared OpenAI client (lazily constructed)."""
    global _client
    if _client is None:
        _client = OpenAI(api_key=settings.openai_api_key)
    return _client


def embed_texts(texts: list[str], batch_size: int = 100) -> list[list[float]]:
    """Embed `texts` in batches, preserving input order."""
    embeddings: list[list[float]] = []
    for i in range(0, len(texts), batch_size):
        batch = texts[i : i + batch_size]
        resp = get_client().embeddings.create(model=settings.embedding_model, input=batch)
        embeddings.extend(d.embedding for d in resp.data)
    return embeddings
