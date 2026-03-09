"""Factory Method demo."""
import io
from models import DemoResult
from patterns.creational.factory_method.implementation import NYPizzaStore, ChicagoPizzaStore


def run_demo() -> DemoResult:
    steps = []
    out = io.StringIO()

    steps.append("Order a cheese pizza from the NY store.")
    ny_store = NYPizzaStore()
    pizza, log = ny_store.order_pizza("cheese")
    out.write(f"Ethan ordered a {pizza.name}\n")
    for line in log:
        out.write(f"  {line}\n")
    out.write("\n")

    steps.append("Order a clam pizza from the Chicago store — same order_pizza() call, different factory.")
    chicago_store = ChicagoPizzaStore()
    pizza, log = chicago_store.order_pizza("clam")
    out.write(f"Joel ordered a {pizza.name}\n")
    for line in log:
        out.write(f"  {line}\n")

    return DemoResult(pattern_name="Factory Method", steps=steps, output=out.getvalue())
