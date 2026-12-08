from app.rag.retriever import _cosine


def test_cosine_identical():
    v = [1.0, 0.0, 0.0]
    assert abs(_cosine(v, v) - 1.0) < 1e-6


def test_cosine_orthogonal():
    assert abs(_cosine([1.0, 0.0], [0.0, 1.0])) < 1e-6


def test_cosine_opposite():
    assert abs(_cosine([1.0, 0.0], [-1.0, 0.0]) + 1.0) < 1e-6


def test_cosine_zero_vector():
    assert _cosine([0.0, 0.0], [1.0, 0.0]) == 0.0
