"""
Template Method Pattern — core implementation.
Head First example: CaffeineBeverage (Tea and Coffee).
"""

from abc import ABC, abstractmethod


class CaffeineBeverage(ABC):
    """Abstract class defining the template method."""

    def prepare_recipe(self) -> list[str]:
        """
        The TEMPLATE METHOD — defines the skeleton.
        Subclasses override brew() and add_condiments() only.
        """
        steps = []
        steps.append(self.boil_water())
        steps.append(self.brew())
        steps.append(self.pour_in_cup())
        if self.customer_wants_condiments():
            steps.append(self.add_condiments())
        return steps

    def boil_water(self) -> str:
        return "Boiling water 🔥"

    def pour_in_cup(self) -> str:
        return "Pouring into cup ☕"

    def customer_wants_condiments(self) -> bool:
        """Hook — subclasses can override to skip condiments."""
        return True

    @abstractmethod
    def brew(self) -> str: ...

    @abstractmethod
    def add_condiments(self) -> str: ...


class Tea(CaffeineBeverage):
    def brew(self) -> str:
        return "Steeping the tea 🍵"

    def add_condiments(self) -> str:
        return "Adding lemon 🍋"


class Coffee(CaffeineBeverage):
    def brew(self) -> str:
        return "Dripping coffee through filter ☕"

    def add_condiments(self) -> str:
        return "Adding sugar and milk 🥛"


class BlackCoffee(Coffee):
    """Uses the hook to skip condiments."""
    def customer_wants_condiments(self) -> bool:
        return False
