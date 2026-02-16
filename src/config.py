import os
from pathlib import Path
from typing import Optional


class Config:
    def __init__(self) -> None:
        self.default_name: str = os.getenv("DEFAULT_NAME", "World")
        self.enable_colors: bool = os.getenv("ENABLE_COLORS", "true").lower() == "true"
        self.show_stats_default: bool = os.getenv("SHOW_STATS", "false").lower() == "true"
        self.counter_file: str = os.getenv("COUNTER_FILE", "counter.json")
        self.log_level: str = os.getenv("LOG_LEVEL", "INFO").upper()
