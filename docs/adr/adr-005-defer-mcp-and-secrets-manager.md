# ADR-005: Defer MCP and a secrets manager — production triggers, not demo scope

**Date:** 2026-12-08
**Status:** Accepted

## Context
The platform is a single-data-source, single-secret RAG demo: it retrieves from one embedded
corpus and uses one secret (`OPENAI_API_KEY`, a Render env var). Two production-grade concerns —
tool integration (MCP) and secrets management (Vault) — are deliberately absent.

## Decision
Do **not** introduce MCP or a secrets manager now. Record the triggers that would reverse this:

1. **MCP (Model Context Protocol)** — introduce when the agent needs tools or external data beyond
   the static corpus (a live compliance database, web search, a case-law/regulatory API, code
   execution), or when the "multi-turn agent loop + tool use" roadmap item lands. MCP standardizes
   tool definitions and invocation instead of bespoke per-tool connectors.
2. **Vault (a secrets manager, or OpenAI Vaults for tool credentials)** — introduce when secrets
   multiply (many API keys / DB credentials across dev, staging, and production, and across
   multiple services) and need rotation, audit, and access control. Today there is one secret, so a
   Render env var is sufficient.

## Rationale
- Keeps the demo simple and stateless (consistent with ADR-001 and ADR-004).
- The boundary is deliberate and documented, not an omission.
- Each concern has a concrete, testable trigger, so the "when" is unambiguous.

## Alternatives considered
- **Add MCP now** — MCP is a skill the operator highlights, but the demo has no tool-use to justify
  it; adding it now would be decoration, not function.
- **Add a secrets manager now** — overkill for a single secret (same reasoning as ADR-004's
  hosted-vector-DB alternative).

## Consequences
**Positive**
- The demo stays minimal; the production path for tool-use and secrets is documented in advance.

**Negative / trade-offs**
- If the portfolio later wants an MCP showcase, that becomes a deliberate follow-up change rather
  than an implied default.
