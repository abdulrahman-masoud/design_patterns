"""
Singleton Pattern — core implementation.
Head First example: ChocolateBoiler.
Uses a thread-safe class-level instance approach.
"""

import threading


class ChocolateBoiler:
    """
    A chocolate boiler that must have exactly one instance.
    Filling or boiling an already-active boiler would be disastrous!
    """
    _instance: "ChocolateBoiler | None" = None
    _lock = threading.Lock()

    def __new__(cls) -> "ChocolateBoiler":
        if cls._instance is None:
            with cls._lock:      # double-checked locking — thread-safe
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._empty = True
                    cls._instance._boiled = False
        return cls._instance

    @classmethod
    def get_instance(cls) -> "ChocolateBoiler":
        return cls()

    @classmethod
    def _reset(cls) -> None:
        """Test helper — reset the singleton (do NOT use in production)."""
        cls._instance = None

    @property
    def is_empty(self) -> bool:
        return self._empty

    @property
    def is_boiled(self) -> bool:
        return self._boiled

    def fill(self) -> str:
        if self.is_empty:
            self._empty = False
            self._boiled = False
            return "Filling the boiler with a milk/chocolate mixture."
        return "⚠️  Boiler already full! Not refilling."

    def drain(self) -> str:
        if not self.is_empty and self.is_boiled:
            self._empty = True
            self._boiled = False
            return "Draining the boiler of the boiled milk and chocolate."
        return "⚠️  Can't drain — boiler is empty or not yet boiled."

    def boil(self) -> str:
        if not self.is_empty and not self.is_boiled:
            self._boiled = True
            return "Bringing the mixture to a boil. 🌡️"
        return "⚠️  Can't boil — already boiled or boiler is empty."

    def __str__(self) -> str:
        return (
            f"ChocolateBoiler @ {hex(id(self))} "
            f"[empty={self._empty}, boiled={self._boiled}]"
        )
