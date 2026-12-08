# Roadmap

> Ordering over dates; each item links to its ADR(s).

## Now
- Refine seed-corpus figures from TriNet domain knowledge (ADR-003).
- Next.js frontend: chat → `POST /query` → answer + citations + token/latency readout.
- Deploy backend to Render free tier (live URL).

## Next
- Cross-encoder re-ranking (ADR-002).
- Multi-turn agent loop + tool use (grows toward the "agentic" name).
- Eval harness: golden set + faithfulness/relevance metrics.

## Later
- Multi-agent orchestration (aligns with JPMC "multi-agent" preference).
- Hosted vector DB + persistence (supersedes ADR-001).
- Tracing integration (Langfuse / LangSmith).
