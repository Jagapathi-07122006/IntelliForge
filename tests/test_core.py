import pytest
from intelliforge.core import inspect_source, assess_quality, generate_improvement_plan


def test_python_metrics():
    source = "def add(a, b):\n    return a + b\n"
    result = inspect_source(source, "python")
    assert result["nonempty_lines"] == 2
    assert result["function_like_count"] == 1


def test_empty_source_rejected():
    with pytest.raises(ValueError, match="not be empty"):
        inspect_source("   ", "python")


def test_non_string_source_rejected():
    with pytest.raises(TypeError, match="string"):
        inspect_source(None)


def test_large_source_signal():
    source = "\n".join("value = 1" for _ in range(205))
    metrics = inspect_source(source)
    result = assess_quality(metrics)
    assert any(item["signal"] == "large_source_block" for item in result["findings"])


def test_unknown_language_has_no_function_count():
    result = inspect_source("some text", "unknown")
    assert result["function_like_count"] is None


def test_plan_contains_limitations():
    result = generate_improvement_plan("def f():\n    return 1\n", "python")
    assert result["improvement_plan"]
    assert result["limitations"]
