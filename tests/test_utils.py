import pytest
from src.utils import format_greeting, get_call_count, validate_name


def test_validate_name_normal():
    assert validate_name("Steph") == "Steph"
    assert validate_name("Alice Bob") == "Alice Bob"


def test_validate_name_too_long():
    with pytest.raises(ValueError, match="too long"):
        validate_name("a" * 51)


def test_validate_name_invalid_chars():
    with pytest.raises(ValueError, match="invalid characters"):
        validate_name("Steph<script>")


def test_format_greeting_fallback():
    assert "Hello, World!" in format_greeting("invalid<script>", use_colors=True)
