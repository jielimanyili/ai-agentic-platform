from app.rag.chunker import chunk_text


def test_chunk_text_empty():
    assert chunk_text("") == []


def test_chunk_text_smaller_than_chunk_size():
    text = "one two three four five"
    chunks = chunk_text(text, chunk_size=10, overlap=2)
    assert chunks == [text]


def test_chunk_text_overlap():
    text = " ".join(f"w{i}" for i in range(100))
    chunks = chunk_text(text, chunk_size=30, overlap=10)
    # step = 20; starts at 0, 20, 40, 60, 80 -> 5 chunks
    assert len(chunks) == 5
    first = chunks[0].split()
    second = chunks[1].split()
    assert first[-10:] == second[:10]  # 10-word overlap


def test_chunk_text_invalid_overlap():
    try:
        chunk_text("a b c", chunk_size=5, overlap=5)
        raise AssertionError("expected ValueError")
    except ValueError:
        pass
