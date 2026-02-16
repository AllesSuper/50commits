from src.utils import format_greeting


def test_format_greeting_with_name():
    assert format_greeting("Steph") == "Hello, Steph!"


def test_format_greeting_without_name():
    assert format_greeting("") == "Hello, World!"


def test_format_greeting_uppercase():
    assert format_greeting("Steph", uppercase=True) == "HELLO, STEPH!"


def test_format_greeting_colors_disabled():
    assert "Fore" not in format_greeting("Steph", use_colors=True)
