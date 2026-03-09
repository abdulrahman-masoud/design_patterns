"""Template Method demo."""
import io
from models import DemoResult
from patterns.behavioral.template_method.implementation import Tea, Coffee, BlackCoffee


def run_demo() -> DemoResult:
    steps = []
    out = io.StringIO()

    def log(line: str):
        out.write(line + "\n")

    steps.append("Prepare Tea — uses shared template, overrides brew/condiments.")
    tea = Tea()
    log("--- Making Tea ---")
    for s in tea.prepare_recipe():
        log(f"  {s}")

    steps.append("Prepare Coffee — different brew and condiment steps.")
    coffee = Coffee()
    log("\n--- Making Coffee ---")
    for s in coffee.prepare_recipe():
        log(f"  {s}")

    steps.append("Prepare BlackCoffee — hook skips condiments entirely.")
    black = BlackCoffee()
    log("\n--- Making Black Coffee (hook: no condiments) ---")
    for s in black.prepare_recipe():
        log(f"  {s}")

    return DemoResult(pattern_name="Template Method", steps=steps, output=out.getvalue())
