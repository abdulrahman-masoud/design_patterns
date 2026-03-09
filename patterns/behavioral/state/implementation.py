"""
State Pattern — core implementation.
Head First example: Gumball Machine.
"""

from abc import ABC, abstractmethod


# ── Forward reference trick ────────────────────────────────────────────────
class State(ABC):
    @abstractmethod
    def insert_quarter(self) -> str: ...

    @abstractmethod
    def eject_quarter(self) -> str: ...

    @abstractmethod
    def turn_crank(self) -> str: ...

    @abstractmethod
    def dispense(self) -> str: ...


# ── Context ────────────────────────────────────────────────────────────────

class GumballMachine:
    def __init__(self, count: int):
        self._count = count
        # States
        self.no_quarter = NoQuarterState(self)
        self.has_quarter = HasQuarterState(self)
        self.sold = SoldState(self)
        self.sold_out = SoldOutState(self)
        # Initial state
        self._state: State = self.sold_out if count == 0 else self.no_quarter

    @property
    def count(self) -> int:
        return self._count

    def set_state(self, state: State) -> None:
        self._state = state

    def release_ball(self) -> str:
        if self._count > 0:
            self._count -= 1
            return "A gumball comes rolling out... 🟡"
        return "No gumballs to dispense!"

    # ── Public interface (delegates to state) ──────────────────────────────

    def insert_quarter(self) -> str:
        return self._state.insert_quarter()

    def eject_quarter(self) -> str:
        return self._state.eject_quarter()

    def turn_crank(self) -> list[str]:
        lines = [self._state.turn_crank(), self._state.dispense()]
        return lines

    def __str__(self) -> str:
        state_name = type(self._state).__name__
        return f"GumballMachine [gumballs={self._count}, state={state_name}]"


# ── Concrete States ────────────────────────────────────────────────────────

class NoQuarterState(State):
    def __init__(self, machine: GumballMachine):
        self._m = machine

    def insert_quarter(self) -> str:
        self._m.set_state(self._m.has_quarter)
        return "You inserted a quarter 💰"

    def eject_quarter(self) -> str:
        return "You haven't inserted a quarter."

    def turn_crank(self) -> str:
        return "You turned, but there's no quarter."

    def dispense(self) -> str:
        return "You need to pay first."


class HasQuarterState(State):
    def __init__(self, machine: GumballMachine):
        self._m = machine

    def insert_quarter(self) -> str:
        return "You can't insert another quarter."

    def eject_quarter(self) -> str:
        self._m.set_state(self._m.no_quarter)
        return "Quarter returned. 💸"

    def turn_crank(self) -> str:
        self._m.set_state(self._m.sold)
        return "You turned the crank... 🔄"

    def dispense(self) -> str:
        return "No gumball dispensed."


class SoldState(State):
    def __init__(self, machine: GumballMachine):
        self._m = machine

    def insert_quarter(self) -> str:
        return "Please wait, dispensing your gumball."

    def eject_quarter(self) -> str:
        return "Sorry, you already turned the crank."

    def turn_crank(self) -> str:
        return "Turning twice doesn't get you another gumball."

    def dispense(self) -> str:
        result = self._m.release_ball()
        if self._m.count == 0:
            self._m.set_state(self._m.sold_out)
        else:
            self._m.set_state(self._m.no_quarter)
        return result


class SoldOutState(State):
    def __init__(self, machine: GumballMachine):
        self._m = machine

    def insert_quarter(self) -> str:
        return "Sorry, the machine is sold out. 😞"

    def eject_quarter(self) -> str:
        return "You can't eject — you haven't inserted a quarter."

    def turn_crank(self) -> str:
        return "You turned but there are no gumballs."

    def dispense(self) -> str:
        return "No gumball dispensed."
