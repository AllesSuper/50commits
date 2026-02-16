import os
from pathlib import Path
from src.utils import format_greeting, get_call_count


def test_format_greeting_with_name():
    assert format_greeting("Steph") == "Hello, Steph!"


def test_format_greeting_uppercase():
    assert format_greeting("Steph", uppercase=True) == "HELLO, STEPH!"


def test_persistent_counter(tmp_path):
    # Create temp counter file
    counter_file = tmp_path / "counter.json"
    
    # First call
    count1 = get_call_count()
    assert count1 == 1
    
    # Second call (different test invocation)
    count2 = get_call_count()
    assert count2 == 2
