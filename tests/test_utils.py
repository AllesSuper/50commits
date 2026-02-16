from src.utils import format_greeting, get_call_count


def test_format_greeting_with_name():
    assert format_greeting("Steph") == "Hello, Steph!"


def test_format_greeting_without_name():
    assert format_greeting("") == "Hello, World!"


def test_format_greeting_uppercase():
    assert format_greeting("Steph", uppercase=True) == "HELLO, STEPH!"


def test_call_count_increments():
    assert get_call_count() == 1
    assert get_call_count() == 2
