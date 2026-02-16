from typing import Optional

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
