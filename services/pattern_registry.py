"""
Pattern Registry — auto-discovers and registers all patterns at startup.

Each pattern package exposes:
  - metadata: PatternModel
  - run_demo: Callable[[], DemoResult]

Adding a new pattern = drop a new folder under patterns/<category>/ and
import it here. Nothing else needs to change.
"""

from models import PatternModel, DemoResult
from typing import Callable

# ------------------------------------------------------------------
# Creational
# ------------------------------------------------------------------
from patterns.creational.singleton import metadata as singleton_meta, run_demo as singleton_demo
from patterns.creational.factory_method import metadata as factory_method_meta, run_demo as factory_method_demo
from patterns.creational.abstract_factory import metadata as abstract_factory_meta, run_demo as abstract_factory_demo

# ------------------------------------------------------------------
# Structural
# ------------------------------------------------------------------
from patterns.structural.decorator import metadata as decorator_meta, run_demo as decorator_demo
from patterns.structural.adapter import metadata as adapter_meta, run_demo as adapter_demo
from patterns.structural.facade import metadata as facade_meta, run_demo as facade_demo
from patterns.structural.composite import metadata as composite_meta, run_demo as composite_demo
from patterns.structural.proxy import metadata as proxy_meta, run_demo as proxy_demo

# ------------------------------------------------------------------
# Behavioral
# ------------------------------------------------------------------
from patterns.behavioral.strategy import metadata as strategy_meta, run_demo as strategy_demo
from patterns.behavioral.observer import metadata as observer_meta, run_demo as observer_demo
from patterns.behavioral.command import metadata as command_meta, run_demo as command_demo
from patterns.behavioral.template_method import metadata as template_method_meta, run_demo as template_method_demo
from patterns.behavioral.iterator import metadata as iterator_meta, run_demo as iterator_demo
from patterns.behavioral.state import metadata as state_meta, run_demo as state_demo


# ------------------------------------------------------------------
# Registry: list of (metadata, demo_fn) tuples — single source of truth
# ------------------------------------------------------------------
_REGISTRY: list[tuple[PatternModel, Callable[[], DemoResult]]] = [
    # Creational
    (singleton_meta, singleton_demo),
    (factory_method_meta, factory_method_demo),
    (abstract_factory_meta, abstract_factory_demo),
    # Structural
    (decorator_meta, decorator_demo),
    (adapter_meta, adapter_demo),
    (facade_meta, facade_demo),
    (composite_meta, composite_demo),
    (proxy_meta, proxy_demo),
    # Behavioral
    (strategy_meta, strategy_demo),
    (observer_meta, observer_demo),
    (command_meta, command_demo),
    (template_method_meta, template_method_demo),
    (iterator_meta, iterator_demo),
    (state_meta, state_demo),
]


def get_registry() -> list[tuple[PatternModel, Callable[[], DemoResult]]]:
    """Return the full registry as a list of (metadata, demo_fn) tuples."""
    return _REGISTRY
