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


def validate_name(name: str) -> str:
    """Validate and sanitize name input."""
    if len(name) > 50:
        raise ValueError("Name too long (max 50 chars)")
    if not name.replace(" ", "").replace("-", "").isalnum():
        raise ValueError("Name contains invalid characters")
    return name.strip()


def format_greeting(name: str, uppercase: bool = False, use_colors: bool = False) -> str:
    """Format greeting message with styling options."""
    try:
        name = validate_name(name)
    except ValueError as e:
        logger.error(f"Validation failed: {e}")
        name = "World"
    
    greeting = f"Hello, {name}!"
    if uppercase:
        greeting = greeting.upper()
    
    if use_colors and COLORS_AVAILABLE:
        greeting = f"{Fore.CYAN}{greeting}{Style.RESET_ALL}"
    
    logger.info(f"Generated greeting for '{name}'")
    return greeting


def get_call_count(counter_file: str = "counter.json") -> int:
    """Get persistent call count from JSON file."""
    counter_path = Path(counter_file)
    if counter_path.exists():
        try:
            with open(counter_path, "r") as f:
                data = json.load(f)
                count = data.get("count", 0)
        except (json.JSONDecodeError, KeyError):
            logger.warning("Invalid counter file, resetting")
            count = 0
    else:
        count = 0
    
    count += 1
    try:
        with open(counter_path, "w") as f:
            json.dump({"count": count}, f)
        logger.debug(f"Counter updated to {count}")
    except IOError as e:
        logger.error(f"Failed to write counter: {e}")
    
    return count
