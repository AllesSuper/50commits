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
    """Validate and sanitize name input.

    Args:
        name: Input name string
        
    Raises:
        ValueError: If name is too long or contains invalid chars
        
    Returns:
        Sanitized name string
    """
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
    
    logger.info(f"Generated greeting for '{name}' (uppercase={uppercase}, colors={use_colors})")
    return greeting


def get_call_count(counter_file: str = "counter.json") -> int:
    """Get persistent call count from JSON file."""
    config = Path(counter_file)
    if config.exists():
        try:
            with open(config, "r") as f:
                data = json.load(f)
                count = data.get("count", 0)
        except (json.JSONDecodeError, KeyError) as e:
            logger.warning(f"Invalid counter file, resetting: {e}")
            count = 0
    else:
        count = 0
    
    count += 1
    try:
        with open(config, "w") as f:
            json.dump({"count": count}, f)
    except IOError as e:
        logger.error(f"Failed to write counter: {e}")
    
    logger.debug(f"Counter updated to {count}")
    return count
