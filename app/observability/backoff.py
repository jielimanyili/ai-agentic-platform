"""Retry/backoff for LLM calls (exponential backoff with jitter)."""

from __future__ import annotations

from openai import APIConnectionError, APITimeoutError, RateLimitError
from tenacity import (
    retry,
    retry_if_exception_type,
    stop_after_attempt,
    wait_random_exponential,
)

# Only retry transient failures — never retry client errors (bad request, auth).
_RETRYABLE = (RateLimitError, APITimeoutError, APIConnectionError)

# Exponential backoff with jitter, capped at 10s, up to 3 attempts.
llm_retry = retry(
    retry=retry_if_exception_type(_RETRYABLE),
    wait=wait_random_exponential(multiplier=1, max=10),
    stop=stop_after_attempt(3),
    reraise=True,
)
