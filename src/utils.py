from typing import Optional
import time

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
    """Get current call count (simplified counter)."""
    if not hasattr(get_call_count, "count"):
        get_call_count.count = 0
    get_call_count.count += 1
    return get_call_count.count
