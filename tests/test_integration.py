import os
import subprocess
import sys
from pathlib import Path


def test_cli_basic_call(capsys):
    """Test basic CLI invocation."""
    result = subprocess.run(
        [sys.executable, "-m", "src.main"], 
        capture_output=True, 
        text=True
    )
    assert result.returncode == 0
    assert "Hello, World!" in result.stdout


def test_cli_with_name(capsys):
    """Test CLI with name argument."""
    result = subprocess.run(
        [sys.executable, "-m", "src.main", "TestUser"],
        capture_output=True,
        text=True
    )
    assert "Hello, TestUser!" in result.stdout
