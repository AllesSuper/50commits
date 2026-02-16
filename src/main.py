import logging
import sys
from argparse import ArgumentParser
from pathlib import Path

__version__ = "0.2.0"

from .config import Config
from .utils import format_greeting, get_call_count


def main() -> None:
    try:
        config = Config()
        logging.getLogger().setLevel(getattr(logging, config.log_level))
        
        parser = ArgumentParser(description="Greeting CLI with validation")
        parser.add_argument("name", nargs="?", default=None)
        parser.add_argument("--uppercase", action="store_true")
        parser.add_argument("--no-colors", action="store_true")
        parser.add_argument("--stats", action="store_true")
        parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
        args = parser.parse_args()
        
        if args.version:
            return
        
        logging.info("CLI started")
        use_colors = config.enable_colors and not args.no_colors
        show_stats = args.stats or config.show_stats_default
        
        name = args.name or config.default_name
        greeting = format_greeting(name, args.uppercase, use_colors)
        call_count = get_call_count(config.counter_file)
        
        print(greeting)
        if show_stats:
            print(f"Total calls: {call_count} (counter: {config.counter_file})")
        
        logging.info("CLI finished successfully")
    except Exception as e:
        logging.error(f"CLI failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
