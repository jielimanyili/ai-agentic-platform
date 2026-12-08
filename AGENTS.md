# AGENTS.md

> Instructions for AI coding agents working in this repo.

## Project
An AI agentic platform: single-turn RAG + LLM observability over state-compliance knowledge.
Stack: Python 3.12, FastAPI, LangGraph, Chroma (in-memory), OpenAI, structlog, tenacity.

## Commands
- install: `pip install -e "./backend[dev]"`
- run: `cd backend && uvicorn app.main:app --reload`
- test: `cd backend && pytest -q`
- lint: `cd backend && ruff check .`

## Conventions
- Python 3.12, type hints on all public signatures, `from __future__ import annotations`.
- Pure functions in `rag/` and `observability/` — no hidden state beyond their stated contract.
- Chunks use the canonical dict shape: `{id, source, chunk_index, text, embedding, score}`.
- Style is enforced by ruff; prose guide: `docs/style-guide.md`.

## Boundaries (non-negotiable)
- Never read or write `.env` or any secret (incl. `OPENAI_API_KEY`).
- Don't add dependencies without asking.
- Don't change architecture — propose an ADR first (`docs/adr/`).
- Run tests + lint before finishing.
- The seed corpus is NOT authoritative — never present it as legal advice.

## Review gates
Every change must pass: architecture fit · correctness · security · test coverage · readability.
See `docs/ai-assisted-development.md`.
