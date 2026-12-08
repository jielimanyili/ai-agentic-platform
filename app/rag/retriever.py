"""Vector retrieval: cosine similarity over stored embeddings."""

from __future__ import annotations

import numpy as np

from app.rag.store import get_collection


def _cosine(a: list[float], b: list[float]) -> float:
    """Cosine similarity between two vectors."""
    va = np.asarray(a)
    vb = np.asarray(b)
    denom = float(np.linalg.norm(va) * np.linalg.norm(vb))
    if denom == 0:
        return 0.0
    return float(np.dot(va, vb) / denom)


def retrieve(
    query_embedding: list[float],
    top_k: int,
    candidate_multiplier: int = 4,
) -> list[dict]:
    """Return the top-k chunks most similar to the query embedding.

    Fetch `top_k * candidate_multiplier` candidates from Chroma, then score them
    ourselves with cosine similarity (surfacing the primitive underneath the
    store), sort descending, and return the top-k.
    """
    col = get_collection()
    total = col.count()
    if total == 0:
        return []

    n = min(total, top_k * candidate_multiplier)
    res = col.query(
        query_embeddings=[query_embedding],
        n_results=n,
        include=["documents", "metadatas", "embeddings"],
    )

    chunks: list[dict] = []
    for i in range(len(res["ids"][0])):
        chunks.append(
            {
                "id": res["ids"][0][i],
                "text": res["documents"][0][i],
                "source": res["metadatas"][0][i].get("source", ""),
                "score": round(_cosine(query_embedding, res["embeddings"][0][i]), 6),
            }
        )

    chunks.sort(key=lambda c: c["score"], reverse=True)
    return chunks[:top_k]
