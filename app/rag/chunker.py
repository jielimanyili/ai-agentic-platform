"""Split documents into overlapping chunks for embedding and retrieval."""

from __future__ import annotations


def chunk_text(text: str, chunk_size: int = 200, overlap: int = 50) -> list[str]:
    """Split `text` into overlapping word-based chunks.

    A sliding window of `chunk_size` words moves by `chunk_size - overlap` words,
    so adjacent chunks share `overlap` words. Overlap keeps context from being cut
    at arbitrary boundaries and improves retrieval recall for questions that span
    sentence boundaries.
    """
    if chunk_size <= overlap:
        raise ValueError("chunk_size must be greater than overlap")

    words = text.split()
    if not words:
        return []

    step = chunk_size - overlap
    chunks: list[str] = []
    for start in range(0, len(words), step):
        chunk = " ".join(words[start : start + chunk_size])
        if chunk:
            chunks.append(chunk)
        if start + chunk_size >= len(words):
            break
    return chunks
