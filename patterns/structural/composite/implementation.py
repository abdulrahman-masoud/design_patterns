"""
Composite Pattern — core implementation.
Head First example: Menu / MenuItem tree.
"""

from abc import ABC, abstractmethod


class MenuComponent(ABC):
    """Common interface for both Menu (composite) and MenuItem (leaf)."""

    def add(self, component: "MenuComponent") -> None:
        raise NotImplementedError("Only composite menus support add().")

    def remove(self, component: "MenuComponent") -> None:
        raise NotImplementedError("Only composite menus support remove().")

    def get_child(self, i: int) -> "MenuComponent":
        raise NotImplementedError("Only composite menus support get_child().")

    @abstractmethod
    def get_name(self) -> str: ...

    @abstractmethod
    def get_description(self) -> str: ...

    @abstractmethod
    def print(self, indent: int = 0) -> list[str]: ...


class MenuItem(MenuComponent):
    """Leaf node — a single dish on the menu."""

    def __init__(self, name: str, description: str, vegetarian: bool, price: float):
        self._name = name
        self._description = description
        self._vegetarian = vegetarian
        self._price = price

    def get_name(self) -> str:
        return self._name

    def get_description(self) -> str:
        return self._description

    def is_vegetarian(self) -> bool:
        return self._vegetarian

    def print(self, indent: int = 0) -> list[str]:
        prefix = "  " * indent
        veg_marker = "(v)" if self._vegetarian else "   "
        return [f"{prefix}{veg_marker} {self._name}, ${self._price:.2f}  -- {self._description}"]


class Menu(MenuComponent):
    """Composite node — can hold other Menus or MenuItems."""

    def __init__(self, name: str, description: str):
        self._name = name
        self._description = description
        self._children: list[MenuComponent] = []

    def add(self, component: MenuComponent) -> None:
        self._children.append(component)

    def remove(self, component: MenuComponent) -> None:
        self._children.remove(component)

    def get_child(self, i: int) -> MenuComponent:
        return self._children[i]

    def get_name(self) -> str:
        return self._name

    def get_description(self) -> str:
        return self._description

    def print(self, indent: int = 0) -> list[str]:
        prefix = "  " * indent
        lines = [f"{prefix}{'─' * 30}"]
        lines.append(f"{prefix}  {self._name.upper()}: {self._description}")
        lines.append(f"{prefix}{'─' * 30}")
        for child in self._children:
            lines.extend(child.print(indent + 1))
        return lines
