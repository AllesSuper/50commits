from typing import Optional
import json
import logging
import os
from pathlib import Path

try:
    from colorama import Fore, Style
    COLORS_AVAILABLE = True
except ImportError:
    COLORS_AVAILABLE = False
    Fore = Style = lambda x: ""


logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)


def format_greeting(name: str, uppercase: bool = False, use_colors: bool = False) -> str:
    """Format greeting message with optional styling."""
    if not name:
        name = "World"
    
    greeting = f"Hello, {name}!"
    if uppercase:
        greeting = greeting.upper()
    
    if use_colors and COLORS_AVAILABLE:
        greeting = f"{Fore.CYAN}{greeting}{Style.RESET_ALL}"
    
    logger.info(f"Generated greeting for '{name}' (uppercase={uppercase}, colors={use_colors})")
    return greeting


def get_call_count() -> int:
    """Get persistent call count from file."""
    config = Path("counter.json")
    if config.exists():
        with open(config, "r") as f:
            data = json.load(f)
            count = data.get("count", 0)
    else:
        count = 0
    
    count += 1
    with open(config, "w") as f:
        json.dump({"count": count}, f)
    
    logger.debug(f"Counter updated to {count}")
    return count
