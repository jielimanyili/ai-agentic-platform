"""Chroma vector store wrapper (embedded/in-memory by default)."""

from __future__ import annotations

import chromadb

from app.config import settings

_collection: chromadb.Collection | None = None


def get_collection() -> chromadb.Collection:
    """Return (and lazily create) the shared Chroma collection.

    In-memory by default (no persistence) — the app re-ingests the corpus on
    startup, which is the right tradeoff for a free-tier demo. Set
    CHROMA_PERSIST_DIR to persist to disk instead.
    """
    global _collection
    if _collection is None:
        if settings.chroma_persist_dir:
            client: chromadb.ClientAPI = chromadb.PersistentClient(path=settings.chroma_persist_dir)
        else:
            client = chromadb.Client()
        _collection = client.get_or_create_collection(name="compliance")
    return _collection


def reset_collection() -> None:
    """Delete all documents from the collection (called before re-ingest)."""
    col = get_collection()
    if col.count() > 0:
        col.delete(ids=col.get()["ids"])


def add_chunks(chunks: list[dict]) -> None:
    """Add pre-embedded chunks to the store.

    Each chunk dict must include: id, text, embedding, source, chunk_index.
    """
    if not chunks:
        return
    col = get_collection()
    col.add(
        ids=[c["id"] for c in chunks],
        documents=[c["text"] for c in chunks],
        embeddings=[c["embedding"] for c in chunks],
        metadatas=[{"source": c["source"], "chunk_index": c["chunk_index"]} for c in chunks],
    )
