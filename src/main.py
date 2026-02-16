import sys

from .utils import format_greeting


def main() -> None:
    """
    Einfaches CLI, das eine Nachricht ausgibt.
    """
    name = sys.argv[1] if len(sys.argv) > 1 else "World"
    print(format_greeting(name))


if __name__ == "__main__":
    main()
