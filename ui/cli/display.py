"""
Console UI — display helpers.
All rendering logic lives here so app.py stays clean.
Uses only the standard library — no third-party UI framework needed.
"""

import os
import textwrap


# ── Terminal helpers ───────────────────────────────────────────────────────

def clear():
    os.system("cls" if os.name == "nt" else "clear")


def width() -> int:
    try:
        return min(os.get_terminal_size().columns, 100)
    except OSError:
        return 80


def hr(char: str = "─") -> str:
    return char * width()


def header(title: str) -> None:
    w = width()
    print("\n" + "═" * w)
    print(f"  {title}")
    print("═" * w)


def subheader(title: str) -> None:
    print(f"\n{'─' * width()}")
    print(f"  {title}")
    print("─" * width())


def bullet_list(items: list[str], colour_code: str = "") -> None:
    reset = "\033[0m" if colour_code else ""
    for item in items:
        wrapped = textwrap.fill(item, width() - 6, subsequent_indent="       ")
        print(f"  {colour_code}•{reset} {wrapped}")


def numbered_list(items: list, label_fn=str) -> None:
    for i, item in enumerate(items, 1):
        print(f"  [{i:2}] {label_fn(item)}")


def prompt(msg: str = "Your choice") -> str:
    try:
        return input(f"\n  ➜  {msg}: ").strip()
    except (EOFError, KeyboardInterrupt):
        print()
        return "q"


# ── ANSI colour helpers ────────────────────────────────────────────────────
# Keep a tiny colour palette — no third-party lib needed.

BOLD    = "\033[1m"
DIM     = "\033[2m"
CYAN    = "\033[96m"
GREEN   = "\033[92m"
YELLOW  = "\033[93m"
MAGENTA = "\033[95m"
RED     = "\033[91m"
RESET   = "\033[0m"


def coloured(text: str, *codes: str) -> str:
    return "".join(codes) + text + RESET
