import os
import logging
from src.config import Config


def test_config_default_name():
    os.environ.pop("DEFAULT_NAME", None)
    config = Config()
    assert config.default_name == "World"


def test_config_log_level_default():
    os.environ.pop("LOG_LEVEL", None)
    config = Config()
    assert config.log_level == "INFO"


def test_config_log_level_debug():
    os.environ["LOG_LEVEL"] = "DEBUG"
    config = Config()
    assert config.log_level == "DEBUG"
