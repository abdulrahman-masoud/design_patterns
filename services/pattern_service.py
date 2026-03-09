"""
Pattern Service — the public API consumed by any UI layer.

Rules:
  - Only import from models/ and services/
  - Never import UI frameworks
  - Every function is pure (no side effects except run_demo)
"""

from models import PatternModel, PatternType, DemoResult
from services.pattern_registry import get_registry


def get_all_patterns() -> list[PatternModel]:
    """Return all registered patterns sorted by chapter."""
    return sorted(
        [meta for meta, _ in get_registry()],
        key=lambda p: p.head_first_chapter,
    )


def get_patterns_by_type(pattern_type: PatternType) -> list[PatternModel]:
    """Return all patterns that belong to the given GOF category."""
    return [p for p in get_all_patterns() if p.type == pattern_type]


def get_pattern(name: str) -> PatternModel:
    """
    Return a single pattern by name (case-insensitive).

    Raises:
        ValueError: if no pattern with that name is registered.
    """
    name_lower = name.lower()
    for meta, _ in get_registry():
        if meta.name.lower() == name_lower:
            return meta
    raise ValueError(f"No pattern named '{name}' found in the registry.")


def run_demo(name: str) -> DemoResult:
    """
    Execute the live demonstration for a pattern by name (case-insensitive).

    Raises:
        ValueError: if no pattern with that name is registered.
    """
    name_lower = name.lower()
    for meta, demo_fn in get_registry():
        if meta.name.lower() == name_lower:
            return demo_fn()
    raise ValueError(f"No pattern named '{name}' found in the registry.")


def search_patterns(keyword: str) -> list[PatternModel]:
    """
    Search patterns by keyword across name, intent, and motivation fields.
    Returns patterns whose metadata contains the keyword (case-insensitive).
    """
    kw = keyword.lower()
    return [
        p for p in get_all_patterns()
        if kw in p.name.lower()
        or kw in p.intent.lower()
        or kw in p.motivation.lower()
    ]
