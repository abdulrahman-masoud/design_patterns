"""
Proxy Pattern — core implementation.
Head First example: Gumball Machine Monitor (Remote Proxy simulation).
"""

from abc import ABC, abstractmethod


class GumballMachineInterface(ABC):
    @abstractmethod
    def get_count(self) -> int: ...

    @abstractmethod
    def get_location(self) -> str: ...

    @abstractmethod
    def get_state(self) -> str: ...


class RealGumballMachine(GumballMachineInterface):
    """The actual machine sitting somewhere on the network."""

    def __init__(self, location: str, count: int):
        self._location = location
        self._count = count
        self._state = "No Quarter"

    def get_count(self) -> int:
        return self._count

    def get_location(self) -> str:
        return self._location

    def get_state(self) -> str:
        return self._state

    def insert_quarter(self) -> str:
        self._state = "Has Quarter"
        return "Quarter inserted."

    def turn_crank(self) -> str:
        if self._count > 0:
            self._count -= 1
            self._state = "Sold"
            return "Gumball dispensed!"
        self._state = "Sold Out"
        return "Out of gumballs."


class GumballMachineProxy(GumballMachineInterface):
    """
    Remote Proxy: provides the same interface as RealGumballMachine but
    controls access and could serialize calls over the network.
    Here we simulate network transparency locally.
    """

    def __init__(self, real_machine: RealGumballMachine):
        self._real = real_machine
        self._access_log: list[str] = []

    def get_count(self) -> int:
        self._access_log.append("count accessed")
        return self._real.get_count()

    def get_location(self) -> str:
        self._access_log.append("location accessed")
        return self._real.get_location()

    def get_state(self) -> str:
        self._access_log.append("state accessed")
        return self._real.get_state()

    @property
    def access_log(self) -> list[str]:
        return list(self._access_log)

    def __str__(self) -> str:
        return (
            f"Gumball Machine (via Proxy)\n"
            f"  Location : {self.get_location()}\n"
            f"  Inventory: {self.get_count()} gumballs\n"
            f"  State    : {self.get_state()}"
        )
