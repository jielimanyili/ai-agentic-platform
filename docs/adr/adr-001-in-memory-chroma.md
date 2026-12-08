# ADR-001: In-memory Chroma over a hosted/persistent vector DB

**Date:** 2026-12-07
**Status:** Accepted

## Context
The pipeline needs a vector store for embeddings + similarity search. Options range from a pure
in-memory cosine search to a hosted vector DB (Pinecone / pgvector / Weaviate). The corpus is tiny
(~5 docs, ~200 chunks) and the deploy target is Render's free tier (ephemeral filesystem).

## Decision
Use Chroma in **embedded, in-memory mode** (no persistence), and **re-ingest the corpus on every
startup** via `seed/ingest.py`.

## Rationale
- Free-tier Render has no persistent disk; persisted data would be lost on each spin-down anyway.
- The corpus is small enough to embed in seconds, so re-ingesting on startup is cheap and stateless.
- Chroma gives a real vector-store API (the "I used Chroma" credibility) at zero operational cost.

## Alternatives considered
- **Pinecone / pgvector / Weaviate (hosted)** — requires a service, an account, and cost; overkill for a demo.
- **Pure numpy cosine search** — fewer moving parts, but loses the "used a real vector store" story.
- **Persistent Chroma** — pointless on an ephemeral free tier.

## Consequences
**Positive**
- Zero infrastructure, fully stateless, trivially deployable.
- Still a genuine vector-store API.

**Negative / trade-offs**
- No persistence across restarts (acceptable — re-ingest takes seconds).
- Not the "operated at scale" story; a hosted DB would be the production move.
