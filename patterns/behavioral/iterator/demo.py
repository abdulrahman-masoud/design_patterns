"""Iterator demo."""
import io
from models import DemoResult
from patterns.behavioral.iterator.implementation import BreakfastMenu, DinnerMenu, Waitress


def run_demo() -> DemoResult:
    steps = []
    out = io.StringIO()

    steps.append("Create BreakfastMenu (dict-backed) and DinnerMenu (list-backed).")
    breakfast = BreakfastMenu()
    dinner = DinnerMenu()
    waitress = Waitress(breakfast, dinner)

    steps.append(
        "Waitress calls print_menu() — uses iterators to traverse both menus "
        "without caring about internal data structures."
    )
    lines = waitress.print_menu()
    out.write("\n".join(lines))

    return DemoResult(pattern_name="Iterator", steps=steps, output=out.getvalue())
