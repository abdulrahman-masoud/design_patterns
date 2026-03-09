"""Singleton demo — ChocolateBoiler."""
import io
from models import DemoResult
from patterns.creational.singleton.implementation import ChocolateBoiler


def run_demo() -> DemoResult:
    ChocolateBoiler._reset()   # ensure clean state for demo
    steps = []
    out = io.StringIO()

    steps.append("Get two references via get_instance() — they must be the same object.")
    boiler1 = ChocolateBoiler.get_instance()
    boiler2 = ChocolateBoiler.get_instance()
    out.write(f"boiler1 id: {hex(id(boiler1))}\n")
    out.write(f"boiler2 id: {hex(id(boiler2))}\n")
    same = "✅ SAME instance!" if boiler1 is boiler2 else "❌ DIFFERENT instances!"
    out.write(f"Same object? {same}\n\n")

    steps.append("Run the boiler through its fill → boil → drain lifecycle.")
    out.write(boiler1.fill() + "\n")
    out.write(boiler2.fill() + "\n")   # second fill should be blocked
    out.write(boiler1.boil() + "\n")
    out.write(boiler1.drain() + "\n")

    return DemoResult(pattern_name="Singleton", steps=steps, output=out.getvalue())
