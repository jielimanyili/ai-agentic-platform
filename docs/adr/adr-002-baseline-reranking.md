# ADR-002: Cosine-similarity baseline re-ranking over a cross-encoder

**Date:** 2026-12-07
**Status:** Accepted

## Context
After retrieval, results can be re-ranked to improve relevance. The textbook options are a
cross-encoder (e.g. BGE-reranker / ms-marco) or an LLM re-ranker; the baseline is the vector score
itself.

## Decision
Use **cosine similarity as the re-ranking baseline** (re-sort by vector score), and defer a
cross-encoder to a later pass.

## Rationale
- Workspace ADR-011 time-boxes scope: "not … advanced re-ranking."
- The cosine score is already what retrieval uses; it demonstrates the primitive without extra
  dependencies or a heavy model.
- The corpus is small and topically distinct, so retrieval precision is already high.

## Alternatives considered
- **Cross-encoder (BGE-reranker)** — better recall@k on ambiguous queries, but adds a model + latency.
- **LLM re-ranker** — flexible but costly and non-deterministic.

## Consequences
**Positive**
- Minimal dependencies, fast, deterministic.

**Negative / trade-offs**
- Lower recall@k on hard/ambiguous queries than a cross-encoder.
- "Re-ranking" is currently near-trivial (a re-sort); the honest upgrade path is documented here.
