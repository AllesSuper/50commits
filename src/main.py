import sys
from argparse import ArgumentParser

from .utils import format_greeting


def main() -> None:
    parser = ArgumentParser(description="Simple greeting CLI")
    parser.add_argument("name", nargs="?", default="World")
    parser.add_argument("--uppercase", action="store_true")
    args = parser.parse_args()
    print(format_greeting(args.name, args.uppercase))


if __name__ == "__main__":
    main()
