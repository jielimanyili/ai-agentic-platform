# AI Agentic Platform

An AI agentic platform that demonstrates **RAG (Retrieval-Augmented Generation)** + **LLM
observability** over **state compliance knowledge** — the domain I worked in for 12 years at TriNet
(multi-state HR/benefits/payroll compliance).

**Stack:** FastAPI · LangGraph · Chroma (embedded) · OpenAI (`gpt-4o-mini` + `text-embedding-3-small`)
· structlog · tenacity.

## Why this project

Compliance questions are **state-specific and exact** — "what's the breach-notification deadline in
California?" must return the *California* answer with a citation, never a blended or hallucinated
number. That is the canonical RAG use case: the model grounds its answer in the retrieved chunk, and
every step (tokens, latency, retries) is observable.

## Architecture

```
POST /query
   │
   ▼
LangGraph agent:  retrieve ──► generate
                    │             │
                    ▼             ▼
             embed → cosine    LLM (grounded answer,
             search → re-rank    with [n] citations)
                    │
                    ▼
             observability: structlog JSON logs · token tracking · retry/backoff
```

Pipeline: **chunk → embed → store (Chroma) → retrieve (cosine similarity) → re-rank → generate
(grounded answer with citations)** — with token/latency tracking around every LLM call.

## Project layout

```
app/
├── main.py                 # FastAPI entrypoint + /query, /health
├── config.py               # pydantic-settings (env-driven)
├── schemas.py              # request/response models
├── agent/graph.py          # LangGraph retrieve → generate loop
├── rag/
│   ├── chunker.py          # overlapping word-based chunking
│   ├── embedder.py         # OpenAI embeddings (batched)
│   ├── store.py            # Chroma collection (in-memory)
│   ├── retriever.py        # cosine similarity retrieval
│   └── reranker.py         # re-ranking (baseline; cross-encoder upgrade)
├── observability/
│   ├── logger.py           # structlog JSON logging
│   ├── tokens.py           # token-usage tracking
│   └── backoff.py          # exponential backoff + jitter
└── seed/
    ├── ingest.py           # corpus → chunk → embed → store
    └── corpus/*.md         # 5 state-compliance documents
```

## Documentation

- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) — system shape, components, data model, honesty boundary.
- [`docs/adr/`](docs/adr/) — decision log (in-memory Chroma · baseline re-ranking · compliance corpus).
- [`docs/ROADMAP.md`](docs/ROADMAP.md) — Now / Next / Later.
- [`docs/PHASES.md`](docs/PHASES.md) — work breakdown + status.
- [`AGENTS.md`](AGENTS.md) — AI-agent instructions; [`docs/style-guide.md`](docs/style-guide.md) — prose conventions; [`docs/ai-assisted-development.md`](docs/ai-assisted-development.md) — AI review gates.

## Run locally

```bash
cd projects/ai-agentic-platform
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env          # then add your OPENAI_API_KEY
uvicorn app.main:app --reload
```

- `GET /health` → `{"status": "ok"}`
- `POST /query` → `{"question": "What are California's data-breach notification requirements?"}`

### Example response

```json
{
  "answer": "California requires breach notice ... [1][2]",
  "citations": [
    {"chunk_id": "data_breach_notification:0", "source": "data_breach_notification", "text": "...", "score": 0.83}
  ],
  "tokens": {"model": "gpt-4o-mini", "input_tokens": 512, "output_tokens": 96, "total_tokens": 608},
  "latency_ms": 1402
}
```

## Deploy (Render free tier)

`render.yaml` is included. Push to a repo, connect on Render as a **Blueprint**, add the
`OPENAI_API_KEY` env var, and it deploys the FastAPI service on the free plan. The corpus re-ingests
on startup (in-memory Chroma — no persistence needed).

## The seed corpus

Five documents under `app/seed/corpus/`:

1. `data_breach_notification.md` — state-by-state breach-notification deadlines
2. `ccpa.md` — California Consumer Privacy Act
3. `payroll_minimum_wage.md` — state minimum wage / overtime / pay frequency
4. `money_transmission.md` — state money-transmitter licensing
5. `paid_leave.md` — state paid family and medical leave

**These are seed content, not authoritative.** Refine the exact figures (deadlines, thresholds,
wage rates) from your TriNet domain knowledge before demoing — the RAG mechanics are complete
regardless; only the numbers are placeholders.

## Tests

```bash
pytest -q
```

Pure-function tests for the chunker, cosine similarity, and token tracking (no API key required).
