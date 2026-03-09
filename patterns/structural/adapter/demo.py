"""Adapter demo."""
import io
from models import DemoResult
from patterns.structural.adapter.implementation import MallardDuck, WildTurkey, TurkeyAdapter


def run_demo() -> DemoResult:
    steps = []
    out = io.StringIO()

    def test_duck(duck, name):
        out.write(f"--- {name} ---\n")
        out.write(f"  Quack: {duck.quack()}\n")
        out.write(f"  Fly:   {duck.fly()}\n\n")

    steps.append("Real MallardDuck quacks and flies natively.")
    test_duck(MallardDuck(), "MallardDuck")

    steps.append("TurkeyAdapter wraps WildTurkey — client sees it as a Duck.")
    turkey = WildTurkey()
    adapter = TurkeyAdapter(turkey)
    test_duck(adapter, "TurkeyAdapter (WildTurkey wrapped)")

    return DemoResult(pattern_name="Adapter", steps=steps, output=out.getvalue())
