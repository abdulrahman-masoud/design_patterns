"""Proxy demo."""
import io
from models import DemoResult
from patterns.structural.proxy.implementation import RealGumballMachine, GumballMachineProxy


def run_demo() -> DemoResult:
    steps = []
    out = io.StringIO()

    steps.append("Create a real Gumball Machine in 'Chicago'.")
    real = RealGumballMachine("Chicago, IL", 112)

    steps.append("Wrap it in a proxy — client only talks to the proxy.")
    proxy = GumballMachineProxy(real)

    steps.append("Monitor the machine through the proxy — calls are transparently forwarded.")
    out.write(str(proxy) + "\n\n")

    steps.append("All access is logged by the proxy without the real machine knowing.")
    out.write("Proxy access log:\n")
    for entry in proxy.access_log:
        out.write(f"  → {entry}\n")

    steps.append("Interact with the real machine directly, then re-check via proxy.")
    real.insert_quarter()
    real.turn_crank()
    out.write(f"\nAfter a sale (via real machine):\n{proxy}\n")

    return DemoResult(pattern_name="Proxy", steps=steps, output=out.getvalue())
