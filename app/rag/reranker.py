"""Re-ranking stage (baseline: score-based; production: cross-encoder)."""

from __future__ import annotations


def rerank(candidates: list[dict]) -> list[dict]:
    """Re-rank retrieved candidates.

    Baseline implementation: keep the vector-similarity ranking (already sorted
    by score). This is a deliberate placeholder for the production path — a
    cross-encoder (e.g. BGE-reranker / ms-marco) or an LLM re-ranker would
    re-score each candidate for query relevance and typically lifts recall@k
    materially on ambiguous queries.
    """
    return sorted(candidates, key=lambda c: c["score"], reverse=True)
