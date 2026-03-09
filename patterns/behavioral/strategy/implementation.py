"""
Strategy Pattern — core implementation.
Head First example: SimUDuck app.
"""

from abc import ABC, abstractmethod


# ── Behavior interfaces ────────────────────────────────────────────────────

class FlyBehavior(ABC):
    @abstractmethod
    def fly(self) -> str: ...


class QuackBehavior(ABC):
    @abstractmethod
    def quack(self) -> str: ...


# ── Concrete fly behaviors ─────────────────────────────────────────────────

class FlyWithWings(FlyBehavior):
    def fly(self) -> str:
        return "I'm flying with wings! 🪽"


class FlyNoWay(FlyBehavior):
    def fly(self) -> str:
        return "I can't fly. 🚫"


class FlyRocketPowered(FlyBehavior):
    def fly(self) -> str:
        return "I'm flying with a rocket! 🚀"


# ── Concrete quack behaviors ───────────────────────────────────────────────

class Quack(QuackBehavior):
    def quack(self) -> str:
        return "Quack! 🦆"


class Squeak(QuackBehavior):
    def quack(self) -> str:
        return "Squeak! 🐭"


class MuteQuack(QuackBehavior):
    def quack(self) -> str:
        return "<< Silence >> 🤫"


# ── Duck context ───────────────────────────────────────────────────────────

class Duck(ABC):
    def __init__(self, fly_behavior: FlyBehavior, quack_behavior: QuackBehavior):
        self.fly_behavior = fly_behavior
        self.quack_behavior = quack_behavior

    def perform_fly(self) -> str:
        return self.fly_behavior.fly()

    def perform_quack(self) -> str:
        return self.quack_behavior.quack()

    def set_fly_behavior(self, fb: FlyBehavior) -> None:
        """Change fly strategy at runtime."""
        self.fly_behavior = fb

    def set_quack_behavior(self, qb: QuackBehavior) -> None:
        """Change quack strategy at runtime."""
        self.quack_behavior = qb

    @abstractmethod
    def display(self) -> str: ...


# ── Concrete ducks ─────────────────────────────────────────────────────────

class MallardDuck(Duck):
    def __init__(self):
        super().__init__(FlyWithWings(), Quack())

    def display(self) -> str:
        return "I'm a real Mallard duck. 🦆"


class RubberDuck(Duck):
    def __init__(self):
        super().__init__(FlyNoWay(), Squeak())

    def display(self) -> str:
        return "I'm a rubber duck. 🛁"


class DecoyDuck(Duck):
    def __init__(self):
        super().__init__(FlyNoWay(), MuteQuack())

    def display(self) -> str:
        return "I'm a wooden decoy duck. 🪵"
