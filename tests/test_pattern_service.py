"""
Test suite for the pattern service layer.
Run with: python -m pytest tests/ -v
"""

import sys
import os

# Ensure project root is on the path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from models import PatternType
from services import (
    get_all_patterns,
    get_patterns_by_type,
    get_pattern,
    run_demo,
)
from services.pattern_service import search_patterns


# ── Registry & get_all_patterns ───────────────────────────────────────────

def test_all_patterns_count():
    patterns = get_all_patterns()
    assert len(patterns) == 14, f"Expected 14 patterns, got {len(patterns)}"


def test_all_patterns_sorted_by_chapter():
    patterns = get_all_patterns()
    chapters = [p.head_first_chapter for p in patterns]
    assert chapters == sorted(chapters), "Patterns should be sorted by chapter"


# ── get_patterns_by_type ───────────────────────────────────────────────────

def test_creational_count():
    creational = get_patterns_by_type(PatternType.CREATIONAL)
    assert len(creational) == 3  # Singleton, Factory Method, Abstract Factory

def test_structural_count():
    structural = get_patterns_by_type(PatternType.STRUCTURAL)
    assert len(structural) == 5  # Decorator, Adapter, Facade, Composite, Proxy

def test_behavioral_count():
    behavioral = get_patterns_by_type(PatternType.BEHAVIORAL)
    assert len(behavioral) == 6  # Strategy, Observer, Command, Template Method, Iterator, State


# ── get_pattern ────────────────────────────────────────────────────────────

@pytest.mark.parametrize("name", [
    "Strategy", "Observer", "Decorator", "Abstract Factory",
    "Singleton", "Command", "Template Method", "Iterator", "State",
    "Adapter", "Facade", "Composite", "Proxy",
])
def test_get_pattern_by_name(name: str):
    pattern = get_pattern(name)
    assert pattern.name == name


def test_get_pattern_case_insensitive():
    p1 = get_pattern("strategy")
    p2 = get_pattern("STRATEGY")
    p3 = get_pattern("Strategy")
    assert p1 is p2 is p3


def test_get_pattern_not_found():
    with pytest.raises(ValueError, match="No pattern named"):
        get_pattern("FlyweightPattern")


# ── run_demo ───────────────────────────────────────────────────────────────

@pytest.mark.parametrize("name", [
    "Strategy", "Observer", "Decorator", "Abstract Factory",
    "Singleton", "Command", "Template Method", "Iterator", "State",
    "Adapter", "Facade", "Composite", "Proxy",
])
def test_run_demo_returns_result(name: str):
    from models import DemoResult
    result = run_demo(name)
    assert isinstance(result, DemoResult)
    assert result.pattern_name == name
    assert len(result.steps) > 0
    assert isinstance(result.output, str)


def test_run_demo_not_found():
    with pytest.raises(ValueError):
        run_demo("NonExistentPattern")


# ── search_patterns ────────────────────────────────────────────────────────

def test_search_by_name():
    results = search_patterns("factory")
    names = [p.name for p in results]
    assert "Factory Method" in names
    assert "Abstract Factory" in names


def test_search_case_insensitive():
    results = search_patterns("SINGLETON")
    assert any(p.name == "Singleton" for p in results)


def test_search_no_results():
    results = search_patterns("xyzzy_nonexistent_12345")
    assert results == []

