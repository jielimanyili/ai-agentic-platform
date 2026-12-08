# ADR-003: State-compliance corpus as the demo domain

**Date:** 2026-12-07
**Status:** Accepted

## Context
The platform needs a corpus to demonstrate retrieval. Candidates included generic AI/agentic
references, the design-system docs, and state-compliance knowledge.

## Decision
Seed the corpus with **state-by-state compliance knowledge** (breach notification, CCPA, payroll,
money transmission, paid leave).

## Rationale
- It is the canonical RAG use case: exact, cited, state-specific regulatory facts.
- It is Jie's authentic domain (12 years at TriNet in multi-state HR/benefits/payroll compliance).
- It resonates with the JPMC target (a regulated financial institution).

## Alternatives considered
- **Generic AI/agentic docs** — universally readable but forgettable.
- **Design-system docs** — authentic to ADR-010 but niche for a front-end/AI recruiter.

## Consequences
**Positive**
- Memorable, relevant, authentic demo story.

**Negative / trade-offs**
- The seed content is generalized and must be refined against authoritative sources before demoing.
