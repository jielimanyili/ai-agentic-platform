# Phases

| Phase | Goal | Deliverables | Depends on | Status |
|---|---|---|---|---|
| 0 | Scaffold Python platform | FastAPI + LangGraph + pyproject + tests + CI | — | ✅ |
| 1 | RAG pipeline | chunker, embedder, Chroma store, retriever, re-ranker | 0 | ✅ |
| 2 | LLM observability | structlog, token tracking, backoff | 1 | ✅ |
| 3 | Seed corpus | 5 compliance docs + ingest | 1 | ✅ |
| 4 | Refine corpus figures | authoritative numbers from TriNet knowledge | 3 | 🟡 |
| 5 | Frontend | Next.js chat UI on Vercel | 1 | ⬜ |
| 6 | Deploy | Render free tier live URL | 1 | ⬜ |

Status legend: ⬜ planned · 🟡 in progress · ✅ done
