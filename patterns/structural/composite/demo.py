"""Composite demo — restaurant menu tree."""
import io
from models import DemoResult
from patterns.structural.composite.implementation import Menu, MenuItem


def run_demo() -> DemoResult:
    steps = []
    out = io.StringIO()

    steps.append("Build a tree of menus: all-day menu with breakfast and dinner sub-menus.")
    all_menus = Menu("ALL MENUS", "All menus combined")
    breakfast_menu = Menu("BREAKFAST MENU", "Breakfast items")
    dinner_menu = Menu("DINNER MENU", "Dinner items")
    dessert_menu = Menu("DESSERT MENU", "Dessert of the day!")

    all_menus.add(breakfast_menu)
    all_menus.add(dinner_menu)

    breakfast_menu.add(MenuItem("K&B Pancake Breakfast", "With eggs", True, 2.99))
    breakfast_menu.add(MenuItem("Regular Pancake Breakfast", "Fried eggs", False, 2.99))
    breakfast_menu.add(MenuItem("Blueberry Pancakes", "Blueberries!", True, 3.49))

    dinner_menu.add(MenuItem("Vegetarian BLT", "Fakin' Bacon with tomato", True, 2.99))
    dinner_menu.add(MenuItem("BLT", "Bacon with tomato", False, 2.99))
    dinner_menu.add(dessert_menu)

    dessert_menu.add(MenuItem("Apple Pie", "With ice cream", True, 1.59))
    dessert_menu.add(MenuItem("Cheesecake", "Blueberry or cherry", True, 1.99))

    steps.append("Print entire tree with one recursive print() call — Composite in action.")
    for line in all_menus.print():
        out.write(line + "\n")

    return DemoResult(pattern_name="Composite", steps=steps, output=out.getvalue())
