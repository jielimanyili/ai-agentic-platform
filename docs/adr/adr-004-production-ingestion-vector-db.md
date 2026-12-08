# ADR-004: Startup re-ingest is demo-scoped; production = offline ingestion + persistent vector DB

**Date:** 2026-12-08
**Status:** Accepted

## Context
ADR-001 chose in-memory Chroma with re-ingest on every startup. That is correct for the demo
(~5 docs, free tier, ephemeral filesystem), but it is not the shape a production system takes:
a real compliance corpus can be thousands of documents, and re-embedding the whole corpus on
every boot is neither feasible nor correct.

## Decision
Record the boundary explicitly so the demo's simplicity reads as a deliberate choice, not an accident:

1. **Demo (current):** ingest at startup into in-memory Chroma (ADR-001). Stateless, zero infra.
2. **Production (documented path):** a separate **offline ingestion pipeline** (batch/async job)
   that chunks + embeds documents into a **persistent vector DB** (Pinecone / Qdrant / Weaviate /
   pgvector), with **incremental, content-hash-versioned** re-embedding of changed docs. The
   serving app only queries the index and never touches the raw corpus.

The code already reflects this boundary: `seed/ingest.py` (indexing) vs `rag/retriever.py` (querying).

## Rationale
- Makes the demo honest: it demonstrates the *query* half of RAG and names the *ingestion* half
  as the production swap.
- The upgrade is a boundary swap, not a rewrite — chunk/embed/retrieve/re-rank logic is unchanged.
- Ties to point-in-time concerns: a compliance answer should be "as of date X", so versioned,
  content-hash-keyed chunks let you reconstruct what the corpus said at any time.

## Alternatives considered
- **Leave it undocumented** — the in-memory choice looks accidental rather than deliberate.
- **Build the hosted vector DB now** — overkill for a demo; adds a service, an account, and cost.

## Consequences
**Positive**
- A recruiter sees a deliberate demo → production story with a clear upgrade path.

**Negative / trade-offs**
- None functional; documentation only. The actual migration (hosted DB + ingestion job) remains
  a "Later" roadmap item that supersedes ADR-001.
