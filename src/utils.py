from typing import Optional
import json
import os
from pathlib import Path

try:
    from colorama import Fore, Style
    COLORS_AVAILABLE = True
except ImportError:
    COLORS_AVAILABLE = False
    Fore = Style = lambda x: ""


def format_greeting(name: str, uppercase: bool = False, use_colors: bool = False) -> str:
    """Format greeting message with optional styling."""
    if not name:
        name = "World"
    
    greeting = f"Hello, {name}!"
    if uppercase:
        greeting = greeting.upper()
    
    if use_colors and COLORS_AVAILABLE:
        greeting = f"{Fore.CYAN}{greeting}{Style.RESET_ALL}"
    
    return greeting


def get_call_count() -> int:
    """Get persistent call count from file."""
    counter_file = Path("counter.json")
    if counter_file.exists():
        with open(counter_file, "r") as f:
            data = json.load(f)
            count = data.get("count", 0)
    else:
        count = 0
    
    count += 1
    with open(counter_file, "w") as f:
        json.dump({"count": count}, f)
    
    return count
