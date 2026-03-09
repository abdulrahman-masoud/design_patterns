"""
Strategy Pattern — demo (SimUDuck).
Returns a DemoResult usable by any UI.
"""

import io
from models import DemoResult
from patterns.behavioral.strategy.implementation import (
    MallardDuck, RubberDuck, DecoyDuck, FlyRocketPowered
)


def run_demo() -> DemoResult:
    steps = []
    out = io.StringIO()

    def log(line: str):
        out.write(line + "\n")

    # Step 1
    steps.append("Create three ducks: Mallard, Rubber, and Decoy.")
    mallard = MallardDuck()
    rubber = RubberDuck()
    decoy = DecoyDuck()

    # Step 2
    steps.append("Each duck performs its built-in fly and quack behaviors.")
    for duck in (mallard, rubber, decoy):
        log(duck.display())
        log(f"  Fly  → {duck.perform_fly()}")
        log(f"  Quack→ {duck.perform_quack()}")
        log("")

    # Step 3 — runtime swap (Strategy shines here)
    steps.append(
        "Swap the Rubber Duck's fly behavior at runtime to RocketPowered — "
        "no subtype change needed!"
    )
    rubber.set_fly_behavior(FlyRocketPowered())
    log("After runtime strategy swap on RubberDuck:")
    log(f"  Fly → {rubber.perform_fly()}")

    return DemoResult(
        pattern_name="Strategy",
        steps=steps,
        output=out.getvalue(),
    )
