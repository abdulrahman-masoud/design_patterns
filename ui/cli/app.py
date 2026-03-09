"""
Console UI — main application loop.
Screens: Home → Category List → Pattern Detail → Run Demo | Search
"""

from services import get_all_patterns, get_patterns_by_type, get_pattern, run_demo
from services.pattern_service import search_patterns
from models import PatternType, PatternModel

from ui.cli.display import (
    clear, header, subheader, bullet_list, numbered_list, prompt,
    coloured, BOLD, CYAN, GREEN, YELLOW, MAGENTA, RED, DIM, RESET, hr,
)


# ── Category config ────────────────────────────────────────────────────────

CATEGORIES = [
    (PatternType.CREATIONAL,  "🏗  Creational",  CYAN),
    (PatternType.STRUCTURAL,  "🏛  Structural",  GREEN),
    (PatternType.BEHAVIORAL,  "🔄  Behavioral",  YELLOW),
]


# ── Screens ────────────────────────────────────────────────────────────────

def screen_home() -> str:
    """Returns: 'c'=categories, 's'=search, 'q'=quit"""
    clear()
    header("Head First Design Patterns  🦆")
    print(f"\n  {coloured('14 patterns', BOLD)} from the book — explore, read, and run live demos.\n")

    all_p = get_all_patterns()
    for pt, label, colour in CATEGORIES:
        count = len(get_patterns_by_type(pt))
        print(f"  {coloured('▶', colour)}  {label}  {coloured(f'({count} patterns)', DIM)}")

    print()
    print(f"  {coloured('[C]', BOLD)} Browse by category")
    print(f"  {coloured('[S]', BOLD)} Search patterns")
    print(f"  {coloured('[Q]', BOLD)} Quit")

    choice = prompt("C / S / Q").lower()
    return choice


def screen_categories() -> str:
    """Returns: chosen PatternType key, or 'b'=back"""
    clear()
    header("Browse by Category")
    for i, (pt, label, colour) in enumerate(CATEGORIES, 1):
        print(f"  {coloured(f'[{i}]', BOLD)} {coloured(label, colour)}")
    print(f"\n  {coloured('[B]', BOLD)} Back")
    choice = prompt("1 / 2 / 3 / B").lower()
    if choice == "b":
        return "b"
    try:
        idx = int(choice) - 1
        return CATEGORIES[idx][0]
    except (ValueError, IndexError):
        return "b"


def screen_pattern_list(pattern_type: PatternType) -> str:
    """Returns: chosen pattern name, or 'b'=back"""
    patterns = get_patterns_by_type(pattern_type)
    _, label, colour = next(c for c in CATEGORIES if c[0] == pattern_type)

    clear()
    header(f"{label} Patterns")
    numbered_list(patterns, lambda p: f"{coloured(p.name, BOLD)}  {coloured(f'Ch.{p.head_first_chapter}', DIM)}")
    print(f"\n  {coloured('[B]', BOLD)} Back")

    choice = prompt("Pattern number or B").lower()
    if choice == "b":
        return "b"
    try:
        idx = int(choice) - 1
        return patterns[idx].name
    except (ValueError, IndexError):
        return "b"


def screen_pattern_detail(name: str) -> str:
    """Returns: 'd'=run demo, 'b'=back"""
    p = get_pattern(name)

    _, label, colour = next(
        (c for c in CATEGORIES if c[0] == p.type),
        (None, p.type.value, "")
    )

    clear()
    header(f"{coloured(p.name, BOLD, colour)}  ·  Chapter {p.head_first_chapter}")

    # Intent
    subheader("Intent")
    print(f"  {p.intent}\n")

    # Motivation
    subheader("Why Use It?")
    import textwrap
    for para in p.motivation.split(". "):
        if para.strip():
            print(textwrap.fill(f"  {para.strip()}.", width=96))
    print()

    # Head First Example
    subheader("Head First Example")
    print(textwrap.fill(f"  {p.head_first_example}", width=96))
    print()

    # Design Principles
    if p.design_principles:
        subheader("Design Principles Applied")
        bullet_list(p.design_principles, CYAN)

    # UML
    subheader("UML Diagram")
    print(coloured(p.uml_ascii, DIM))

    # Pros & Cons
    subheader("Pros")
    bullet_list(p.pros, GREEN)
    subheader("Cons")
    bullet_list(p.cons, RED)

    # Related
    if p.related_patterns:
        subheader("Related Patterns")
        print("  " + "  ·  ".join(coloured(r, MAGENTA) for r in p.related_patterns))

    print(f"\n\n{hr()}")
    print(f"  {coloured('[D]', BOLD)} Run demo    {coloured('[B]', BOLD)} Back")
    choice = prompt("D / B").lower()
    return choice


def screen_demo(name: str) -> None:
    """Runs and displays the pattern demo, then waits for keypress."""
    clear()
    header(f"Demo: {name}")

    result = run_demo(name)

    subheader("Steps")
    for i, step in enumerate(result.steps, 1):
        print(f"  {coloured(str(i), CYAN, BOLD)}. {step}")

    subheader("Output")
    for line in result.output.splitlines():
        print(f"  {line}")

    print(f"\n{hr()}")
    prompt("Press Enter to go back")


def screen_search() -> str:
    """Returns: chosen pattern name, or 'b'=back, or '' if no results."""
    clear()
    header("Search Patterns")
    keyword = prompt("Enter keyword (or B to go back)")
    if keyword.lower() == "b" or not keyword:
        return "b"

    results = search_patterns(keyword)
    if not results:
        print(f"\n  {coloured('No patterns matched', RED)} \"{keyword}\".\n")
        prompt("Press Enter to go back")
        return "b"

    clear()
    header(f"Search results for \"{keyword}\"")
    numbered_list(results, lambda p: f"{coloured(p.name, BOLD)}  {coloured(f'[{p.type.value}]', DIM)}")
    print(f"\n  {coloured('[B]', BOLD)} Back")

    choice = prompt("Pattern number or B").lower()
    if choice == "b":
        return "b"
    try:
        idx = int(choice) - 1
        return results[idx].name
    except (ValueError, IndexError):
        return "b"


# ── Main loop ──────────────────────────────────────────────────────────────

def run() -> None:
    """Top-level navigation loop."""
    while True:
        home = screen_home()

        if home in ("q", ""):
            clear()
            print(f"\n  {coloured('Goodbye! 🦆', BOLD)}\n")
            break

        elif home == "s":
            name = screen_search()
            if name and name != "b":
                _pattern_flow(name)

        elif home in ("c", ""):
            while True:
                cat = screen_categories()
                if cat == "b":
                    break
                while True:
                    name = screen_pattern_list(cat)
                    if name == "b":
                        break
                    _pattern_flow(name)


def _pattern_flow(name: str) -> None:
    """Detail → optional demo → back."""
    while True:
        action = screen_pattern_detail(name)
        if action == "d":
            screen_demo(name)
        else:
            break
