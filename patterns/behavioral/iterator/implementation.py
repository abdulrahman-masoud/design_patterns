"""
Iterator Pattern — core implementation.
Head First example: Unified menu iteration (DinnerMenu / BreakfastMenu).
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class MenuItem:
    name: str
    description: str
    vegetarian: bool
    price: float

    def __str__(self) -> str:
        veg = " (v)" if self.vegetarian else ""
        return f"{self.name}{veg} — ${self.price:.2f}\n  {self.description}"


# ── Iterator interface ─────────────────────────────────────────────────────

class MenuIterator(ABC):
    @abstractmethod
    def has_next(self) -> bool: ...

    @abstractmethod
    def next(self) -> MenuItem: ...


# ── Menus with different internal data structures ──────────────────────────

class DinnerMenu:
    """Stores items in a list."""
    def __init__(self):
        self._items: list[MenuItem] = []
        self._add("Vegetarian BLT", "Fakin' Bacon with tomato", True, 2.99)
        self._add("BLT", "Bacon with tomato", False, 2.99)
        self._add("Soup of the Day", "Soup with a salad", False, 3.29)
        self._add("Hotdog", "Hot dog with relish", False, 3.05)

    def _add(self, name, desc, veg, price):
        self._items.append(MenuItem(name, desc, veg, price))

    def create_iterator(self) -> "DinnerMenuIterator":
        return DinnerMenuIterator(self._items)


class BreakfastMenu:
    """Stores items in a dict (key = name)."""
    def __init__(self):
        self._items: dict[str, MenuItem] = {}
        self._add("K&B Pancake Breakfast", "Pancakes with eggs", True, 2.99)
        self._add("Regular Pancake Breakfast", "Pancakes with fried eggs", False, 2.99)
        self._add("Blueberry Pancakes", "Pancakes and blueberries", True, 3.49)
        self._add("Waffles", "Waffles with berries", True, 3.59)

    def _add(self, name, desc, veg, price):
        self._items[name] = MenuItem(name, desc, veg, price)

    def create_iterator(self) -> "BreakfastMenuIterator":
        return BreakfastMenuIterator(list(self._items.values()))


# ── Concrete Iterators ─────────────────────────────────────────────────────

class DinnerMenuIterator(MenuIterator):
    def __init__(self, items: list[MenuItem]):
        self._items = items
        self._position = 0

    def has_next(self) -> bool:
        return self._position < len(self._items)

    def next(self) -> MenuItem:
        item = self._items[self._position]
        self._position += 1
        return item


class BreakfastMenuIterator(MenuIterator):
    def __init__(self, items: list[MenuItem]):
        self._items = items
        self._position = 0

    def has_next(self) -> bool:
        return self._position < len(self._items)

    def next(self) -> MenuItem:
        item = self._items[self._position]
        self._position += 1
        return item


# ── Client (Waitress) ──────────────────────────────────────────────────────

class Waitress:
    def __init__(self, breakfast_menu: BreakfastMenu, dinner_menu: DinnerMenu):
        self._breakfast = breakfast_menu
        self._dinner = dinner_menu

    def print_menu(self) -> list[str]:
        lines = ["=== BREAKFAST ==="]
        it = self._breakfast.create_iterator()
        while it.has_next():
            lines.append(str(it.next()))
        lines.append("\n=== DINNER ===")
        it = self._dinner.create_iterator()
        while it.has_next():
            lines.append(str(it.next()))
        return lines
