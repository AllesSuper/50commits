import sys
from argparse import ArgumentParser
from pathlib import Path

from .config import Config
from .utils import format_greeting, get_call_count


def main() -> None:
    parser = ArgumentParser(description="Simple greeting CLI with colors")
    parser.add_argument("name", nargs="?", default=None)
    parser.add_argument("--uppercase", action="store_true")
    parser.add_argument("--no-colors", action="store_true", help="Disable colors")
    parser.add_argument("--stats", action="store_true", help="Show call stats")
    args = parser.parse_args()
    
    config = Config()
    use_colors = config.enable_colors and not args.no_colors
    
    name = args.name or config.default_name
    greeting = format_greeting(name, args.uppercase, use_colors)
    call_count = get_call_count()
    
    print(greeting)
    if args.stats:
        print(f"Call #{call_count}")


if __name__ == "__main__":
    main()
