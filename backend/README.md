# Backend — AI Agentic Platform

RAG + LLM observability over state-compliance knowledge.

**Stack:** FastAPI · LangGraph · Chroma (embedded) · OpenAI (`gpt-4o-mini` + `text-embedding-3-small`) · structlog · tenacity.

## Architecture

    POST /query
       |
       v
    LangGraph agent:  retrieve --> generate
                        |            |
                        v            v
                 embed -> cosine   LLM (grounded answer,
                 search -> re-rank   with [n] citations)

Pipeline: chunk -> embed -> store (Chroma) -> retrieve (cosine) -> re-rank -> generate (grounded
answer with citations) — with token/latency tracking around every LLM call.

## Layout

    app/
    ├── main.py                 # FastAPI entrypoint + /query, /health
    ├── config.py               # pydantic-settings (env-driven)
    ├── schemas.py              # request/response models
    ├── agent/graph.py          # LangGraph retrieve -> generate loop
    ├── rag/                    # chunker, embedder, store, retriever, reranker
    ├── observability/          # structlog, token tracking, backoff
    └── seed/                   # ingest + corpus/*.md (5 compliance docs)

## Run

    python -m venv .venv && source .venv/bin/activate
    pip install -e ".[dev]"
    cp .env.example .env          # add OPENAI_API_KEY
    uvicorn app.main:app --reload

- `GET /health` -> `{"status": "ok"}`
- `POST /query` -> `{"question": "..."}` -> answer + citations + tokens + latency_ms

## Documentation

- [`../docs/ARCHITECTURE.md`](../docs/ARCHITECTURE.md) — system shape, components, data model.
- [`../docs/adr/`](../docs/adr/) — decision log.
- [`../docs/ROADMAP.md`](../docs/ROADMAP.md) — Now / Next / Later.
- [`../docs/PHASES.md`](../docs/PHASES.md) — work breakdown + status.

## The seed corpus

Five documents under `app/seed/corpus/` (data_breach_notification, ccpa, payroll_minimum_wage,
money_transmission, paid_leave). **Seed content, not authoritative** — refine figures from TriNet
domain knowledge before demoing.

## Tests

    pytest -q

Pure-function tests for chunker, cosine similarity, and token tracking (no API key required).
