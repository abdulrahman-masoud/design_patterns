"""State demo — Gumball Machine interaction."""
import io
from models import DemoResult
from patterns.behavioral.state.implementation import GumballMachine


def run_demo() -> DemoResult:
    steps = []
    out = io.StringIO()

    def log(line: str):
        out.write(line + "\n")

    steps.append("Create a Gumball Machine loaded with 5 gumballs.")
    machine = GumballMachine(5)
    log(str(machine))
    log("")

    steps.append("Insert quarter, turn crank — happy path.")
    log(machine.insert_quarter())
    for line in machine.turn_crank():
        log(line)
    log(str(machine))
    log("")

    steps.append("Try to eject quarter when none inserted — state prevents it.")
    log(machine.eject_quarter())
    log("")

    steps.append("Insert quarter, then eject it — quarter returned, state reverts.")
    log(machine.insert_quarter())
    log(machine.eject_quarter())
    log(str(machine))
    log("")

    steps.append("Drain remaining gumballs until machine hits SoldOut state.")
    for _ in range(4):
        machine.insert_quarter()
        for line in machine.turn_crank():
            log(line)
    log(str(machine))
    log("")

    steps.append("Try to buy from an empty machine — SoldOut state handles it.")
    log(machine.insert_quarter())

    return DemoResult(pattern_name="State", steps=steps, output=out.getvalue())
