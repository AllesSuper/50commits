from src.utils import format_greeting


def test_format_greeting_with_name():
    assert format_greeting("Steph") == "Hello, Steph!"


def test_format_greeting_without_name():
    assert format_greeting("") == "Hello, World!"
