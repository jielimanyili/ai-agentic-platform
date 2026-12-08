# AI Agentic Platform

An AI agentic platform that demonstrates **RAG (Retrieval-Augmented Generation)** + **LLM
observability** over **state compliance knowledge** — the domain I worked in for 12 years at TriNet
(multi-state HR/benefits/payroll compliance).

## Repository layout

| Directory | What it is | Deploy |
|---|---|---|
| [`backend/`](backend/) | FastAPI · LangGraph · Chroma (embedded) · OpenAI — the RAG service | Render (root `render.yaml`) |
| [`frontend/`](frontend/) | Next.js chat UI (App Router + TypeScript + Tailwind) | Vercel |

- Backend: [`backend/README.md`](backend/README.md) · `docs/` (architecture, ADRs, roadmap)
- Frontend: [`frontend/README.md`](frontend/README.md)

## Quick start

Backend (needs `OPENAI_API_KEY`):

    cd backend
    python -m venv .venv && source .venv/bin/activate
    pip install -e ".[dev]"
    cp .env.example .env
    uvicorn app.main:app --reload

Frontend (separate terminal):

    cd frontend
    npm install
    npm run dev

Open http://localhost:3000 and ask a compliance question.
