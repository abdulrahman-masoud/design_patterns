"""
Abstract Factory Pattern — core implementation.
Head First example: Pizza Ingredient Factories (NY vs Chicago).
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass


# ── Ingredients (Abstract Products) ────────────────────────────────────────

@dataclass
class Dough:
    name: str
    def __str__(self): return self.name

@dataclass
class Sauce:
    name: str
    def __str__(self): return self.name

@dataclass
class Cheese:
    name: str
    def __str__(self): return self.name

@dataclass
class Clams:
    name: str
    def __str__(self): return self.name


# ── Abstract Factory interface ─────────────────────────────────────────────

class PizzaIngredientFactory(ABC):
    @abstractmethod
    def create_dough(self) -> Dough: ...

    @abstractmethod
    def create_sauce(self) -> Sauce: ...

    @abstractmethod
    def create_cheese(self) -> Cheese: ...

    @abstractmethod
    def create_clams(self) -> Clams: ...


# ── Concrete Factories ─────────────────────────────────────────────────────

class NYPizzaIngredientFactory(PizzaIngredientFactory):
    def create_dough(self) -> Dough:
        return Dough("Thin Crust Dough")

    def create_sauce(self) -> Sauce:
        return Sauce("Marinara Sauce")

    def create_cheese(self) -> Cheese:
        return Cheese("Reggiano")

    def create_clams(self) -> Clams:
        return Clams("Fresh Clams from Long Island Sound")


class ChicagoPizzaIngredientFactory(PizzaIngredientFactory):
    def create_dough(self) -> Dough:
        return Dough("Thick Crust Dough")

    def create_sauce(self) -> Sauce:
        return Sauce("Plum Tomato Sauce")

    def create_cheese(self) -> Cheese:
        return Cheese("Shredded Mozzarella")

    def create_clams(self) -> Clams:
        return Clams("Frozen Clams from Chesapeake Bay")


# ── Product (Pizza built from factory-supplied ingredients) ────────────────

class IngredientPizza:
    """
    A pizza that gets its ingredients from an injected factory —
    knows nothing about whether it's NY or Chicago style.
    """
    def __init__(self, name: str, factory: PizzaIngredientFactory):
        self.name = name
        self._factory = factory
        self.dough: Dough | None = None
        self.sauce: Sauce | None = None
        self.cheese: Cheese | None = None
        self.clams: Clams | None = None

    def prepare(self) -> list[str]:
        self.dough = self._factory.create_dough()
        self.sauce = self._factory.create_sauce()
        self.cheese = self._factory.create_cheese()
        return [
            f"Preparing {self.name}:",
            f"  Dough   : {self.dough}",
            f"  Sauce   : {self.sauce}",
            f"  Cheese  : {self.cheese}",
        ]
