"""
Console UI — main entry point for the Design Patterns CLI.

Usage:
    python ui/cli/main.py

Only imports from 'services/' — never from 'patterns/' directly.
"""

import sys
import os

# Make the project root importable regardless of working directory
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from ui.cli.app import run


if __name__ == "__main__":
    run()
