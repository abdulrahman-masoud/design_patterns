"""Decorator demo — Starbuzz Coffee."""
import io
from models import DemoResult
from patterns.structural.decorator.implementation import (
    Espresso, HouseBlend, DarkRoast, Milk, Mocha, Whip, Soy
)


def run_demo() -> DemoResult:
    steps = []
    out = io.StringIO()

    def log_beverage(b):
        out.write(f"  {b.get_description()} → ${b.cost():.2f}\n")

    steps.append("Order an Espresso with no condiments.")
    log_beverage(Espresso())

    steps.append("Wrap DarkRoast with double Mocha and Whip (runtime decoration).")
    dark = DarkRoast()
    dark = Mocha(dark)
    dark = Mocha(dark)
    dark = Whip(dark)
    log_beverage(dark)

    steps.append("Wrap HouseBlend with Soy, Mocha, and Whip.")
    house = HouseBlend()
    house = Soy(house)
    house = Mocha(house)
    house = Whip(house)
    log_beverage(house)

    return DemoResult(pattern_name="Decorator", steps=steps, output=out.getvalue())
