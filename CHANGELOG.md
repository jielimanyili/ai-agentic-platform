# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]
### Added
- Next.js frontend (chat → `/query`).

## [0.1.0] - 2026-12-07
### Added
- FastAPI service: `POST /query`, `GET /health`.
- RAG pipeline: chunk → embed → store (Chroma) → retrieve → re-rank → answer.
- LLM observability: structlog JSON logging, token tracking, exponential backoff + jitter.
- Seed corpus: 5 state-compliance documents.
- Tests (chunker, cosine, token tracking), ruff, GitHub Actions CI, Render blueprint, Dockerfile.
- Standard design-artifact set: `docs/ARCHITECTURE.md`, `docs/adr/`, `docs/ROADMAP.md`, `docs/PHASES.md`.
