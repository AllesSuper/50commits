import sys
from argparse import ArgumentParser
from pathlib import Path

from .config import Config
from .utils import format_greeting, get_call_count


def main() -> None:
    parser = ArgumentParser(description="Greeting CLI with persistent counter")
    parser.add_argument("name", nargs="?", default=None)
    parser.add_argument("--uppercase", action="store_true")
    parser.add_argument("--no-colors", action="store_true")
    parser.add_argument("--stats", action="store_true")
    args = parser.parse_args()
    
    config = Config()
    use_colors = config.enable_colors and not args.no_colors
    show_stats = args.stats or config.show_stats_default
    
    name = args.name or config.default_name
    greeting = format_greeting(name, args.uppercase, use_colors)
    call_count = get_call_count()
    
    print(greeting)
    if show_stats:
        print(f"Total calls: {call_count} (counter: {config.counter_file})")


if __name__ == "__main__":
    main()
