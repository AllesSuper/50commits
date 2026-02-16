import sys
from argparse import ArgumentParser
from pathlib import Path

from .config import Config
from .utils import format_greeting


def main() -> None:
    parser = ArgumentParser(description="Simple greeting CLI with colors")
    parser.add_argument("name", nargs="?", default=None)
    parser.add_argument("--uppercase", action="store_true")
    parser.add_argument("--no-colors", action="store_true", help="Disable colors")
    args = parser.parse_args()
    
    config = Config()
    use_colors = config.enable_colors and not args.no_colors
    
    name = args.name or config.default_name
    print(format_greeting(name, args.uppercase, use_colors))


if __name__ == "__main__":
    main()
