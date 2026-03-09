"""
Decorator Pattern — core implementation.
Head First example: Starbuzz Coffee condiments.
"""

from abc import ABC, abstractmethod


class Beverage(ABC):
    description = "Unknown Beverage"

    def get_description(self) -> str:
        return self.description

    @abstractmethod
    def cost(self) -> float: ...


class CondimentDecorator(Beverage):
    """Abstract decorator — wraps a Beverage."""
    def __init__(self, beverage: Beverage):
        self._beverage = beverage

    @abstractmethod
    def get_description(self) -> str: ...


# ── Concrete beverages ─────────────────────────────────────────────────────

class Espresso(Beverage):
    description = "Espresso ☕"
    def cost(self) -> float:
        return 1.99


class HouseBlend(Beverage):
    description = "House Blend Coffee"
    def cost(self) -> float:
        return 0.89


class DarkRoast(Beverage):
    description = "Dark Roast Coffee"
    def cost(self) -> float:
        return 0.99


# ── Condiment decorators ───────────────────────────────────────────────────

class Milk(CondimentDecorator):
    def get_description(self) -> str:
        return self._beverage.get_description() + ", Milk"

    def cost(self) -> float:
        return self._beverage.cost() + 0.25


class Mocha(CondimentDecorator):
    def get_description(self) -> str:
        return self._beverage.get_description() + ", Mocha"

    def cost(self) -> float:
        return self._beverage.cost() + 0.20


class Whip(CondimentDecorator):
    def get_description(self) -> str:
        return self._beverage.get_description() + ", Whip"

    def cost(self) -> float:
        return self._beverage.cost() + 0.10


class Soy(CondimentDecorator):
    def get_description(self) -> str:
        return self._beverage.get_description() + ", Soy"

    def cost(self) -> float:
        return self._beverage.cost() + 0.15
