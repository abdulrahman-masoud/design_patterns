"""
Adapter Pattern — core implementation.
Head First example: Duck / Turkey adapter.
"""

from abc import ABC, abstractmethod


class Duck(ABC):
    @abstractmethod
    def quack(self) -> str: ...

    @abstractmethod
    def fly(self) -> str: ...


class Turkey(ABC):
    @abstractmethod
    def gobble(self) -> str: ...

    @abstractmethod
    def fly(self) -> str: ...


class MallardDuck(Duck):
    def quack(self) -> str:
        return "Quack! 🦆"

    def fly(self) -> str:
        return "I'm flying a long distance! ✈️"


class WildTurkey(Turkey):
    def gobble(self) -> str:
        return "Gobble gobble! 🦃"

    def fly(self) -> str:
        return "I'm flying a short distance."


class TurkeyAdapter(Duck):
    """Adapts a Turkey to look like a Duck."""
    def __init__(self, turkey: Turkey):
        self._turkey = turkey

    def quack(self) -> str:
        # Translate: quack → gobble
        return self._turkey.gobble()

    def fly(self) -> str:
        # Turkey needs more flaps — emulate by flying 5 times
        return " | ".join(self._turkey.fly() for _ in range(5))
