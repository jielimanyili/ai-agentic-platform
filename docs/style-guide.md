# Style Guide

> Prose conventions that linters/formatters don't cover. Enforced rules live in ruff config; this
> doc is for the rest.

## Python
- Type hints on all public function signatures; `from __future__ import annotations` in every module.
- Docstrings describe *what* and *why*, not *how* (the code shows how).
- Modules are small and single-purpose; imports sorted by ruff (`I`).
- No bare `except:`; no mutable default arguments.

## Naming
- Modules/functions: snake_case; classes: PascalCase; constants: UPPER_SNAKE.
- RAG chunk dicts use the canonical keys: `id`, `source`, `chunk_index`, `text`, `embedding`, `score`.

## Patterns & idioms
- Pure functions in `rag/` and `observability/` — no hidden state or side effects.
- Lazy singletons (OpenAI client, Chroma collection) via a module-level `_x | None` + getter.
- Docstrings that say "seed content — refine" mark non-authoritative data.

## Links
- Linter/format config: `pyproject.toml` (`[tool.ruff]`).
