"""Abstract Factory demo."""
import io
from models import DemoResult
from patterns.creational.abstract_factory.implementation import (
    NYPizzaIngredientFactory, ChicagoPizzaIngredientFactory, IngredientPizza,
)


def run_demo() -> DemoResult:
    steps = []
    out = io.StringIO()

    steps.append("Create the same 'Cheese Pizza' but with two different ingredient factories.")
    ny_factory = NYPizzaIngredientFactory()
    chicago_factory = ChicagoPizzaIngredientFactory()

    ny_pizza = IngredientPizza("Cheese Pizza", ny_factory)
    chicago_pizza = IngredientPizza("Cheese Pizza", chicago_factory)

    steps.append("NY pizza prepares itself using NY ingredients — no code change in the pizza class.")
    out.write("NY Pizza:\n")
    for line in ny_pizza.prepare():
        out.write(f"  {line}\n")

    out.write("\n")
    steps.append("Chicago pizza uses its own factory to source ingredients — same class, different family.")
    out.write("Chicago Pizza:\n")
    for line in chicago_pizza.prepare():
        out.write(f"  {line}\n")

    return DemoResult(pattern_name="Abstract Factory", steps=steps, output=out.getvalue())
