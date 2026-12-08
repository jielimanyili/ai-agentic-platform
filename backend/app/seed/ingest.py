"""Ingest the seed corpus: load markdown -> chunk -> embed -> store."""

from __future__ import annotations

from pathlib import Path

from app.observability.logger import logger
from app.rag.chunker import chunk_text
from app.rag.embedder import embed_texts
from app.rag.store import add_chunks, reset_collection

CORPUS_DIR = Path(__file__).parent / "corpus"


def ingest_corpus() -> int:
    """Load and index all markdown files in the corpus directory.

    Re-ingests from scratch on each startup (stateless demo). Returns the
    number of chunks indexed.
    """
    reset_collection()

    docs = sorted(CORPUS_DIR.glob("*.md"))
    chunks: list[dict] = []
    for path in docs:
        text = path.read_text(encoding="utf-8")
        for idx, chunk in enumerate(chunk_text(text)):
            chunks.append(
                {
                    "id": f"{path.stem}:{idx}",
                    "source": path.stem,
                    "chunk_index": idx,
                    "text": chunk,
                }
            )

    if not chunks:
        logger.warning("no_corpus_files", directory=str(CORPUS_DIR))
        return 0

    texts = [c["text"] for c in chunks]
    embeddings = embed_texts(texts)
    for c, emb in zip(chunks, embeddings, strict=True):
        c["embedding"] = emb

    add_chunks(chunks)
    logger.info("corpus_ingested", documents=len(docs), chunks=len(chunks))
    return len(chunks)
