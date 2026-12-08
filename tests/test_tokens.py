from app.observability.tokens import TokenUsage


def test_token_usage_accumulates():
    t = TokenUsage(model="gpt-4o-mini")
    t.add(100, 50)
    t.add(200, 25)
    assert t.input_tokens == 300
    assert t.output_tokens == 75
    assert t.total == 375


def test_token_usage_as_dict():
    t = TokenUsage(model="gpt-4o-mini")
    t.add(10, 5)
    assert t.as_dict() == {
        "model": "gpt-4o-mini",
        "input_tokens": 10,
        "output_tokens": 5,
        "total_tokens": 15,
    }
