import sys
from argparse import ArgumentParser
from pathlib import Path

from .config import Config
from .utils import format_greeting


def main() -> None:
    parser = ArgumentParser(description="Simple greeting CLI")
    parser.add_argument("name", nargs="?", default=None)
    parser.add_argument("--uppercase", action="store_true")
    args = parser.parse_args()
    
    config = Config()
    name = args.name or config.default_name
    print(format_greeting(name, args.uppercase))


if __name__ == "__main__":
    main()
