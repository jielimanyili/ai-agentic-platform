# Frontend — AI Agentic Platform

Next.js chat UI for the [AI Agentic Platform](../README.md) RAG backend.

**Stack:** Next.js (App Router) · TypeScript · Tailwind CSS v4. Design tokens live in
`app/globals.css` (`@theme`) so light/dark theming is automatic.

It calls `POST /query` on the FastAPI backend and renders the grounded answer, citations
(source + relevance + snippet), and per-call token/latency telemetry.

## Run

    npm install
    cp .env.local.example .env.local   # set NEXT_PUBLIC_API_URL (defaults to http://localhost:8000)
    npm run dev

Open http://localhost:3000. Requires the backend running (`uvicorn app.main:app --reload`,
with `OPENAI_API_KEY` set).

## Deploy

Vercel works out of the box; set `NEXT_PUBLIC_API_URL` to the Render backend URL.
