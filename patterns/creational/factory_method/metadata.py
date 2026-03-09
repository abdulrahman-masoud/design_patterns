"""
Factory Method Pattern — metadata.
Chapter 4: Baking with OO Goodness
"""

from models import PatternModel, PatternType

metadata = PatternModel(
    name="Factory Method",
    type=PatternType.CREATIONAL,
    head_first_chapter=4,
    intent=(
        "Define an interface for creating an object, but let subclasses "
        "decide which class to instantiate. Factory Method lets a class "
        "defer instantiation to subclasses."
    ),
    motivation=(
        "When a class can't anticipate the type of objects it must create, "
        "it delegates that responsibility to a factory method that subclasses "
        "override. This way, the creator class stays loosely coupled from "
        "the concrete product. Principle: 'Depend upon abstractions. Do not "
        "depend upon concrete classes' (Dependency Inversion Principle)."
    ),
    head_first_example=(
        "Pizza Store: PizzaStore defines order_pizza() which calls the "
        "factory method create_pizza(). NYPizzaStore and ChicagoPizzaStore "
        "each override create_pizza() to return their regional pizza types "
        "(NYStyleCheesePizza, ChicagoStyleCheesePizza, etc.)."
    ),
    uml_ascii="""
  ┌──────────────────────────────┐
  │     <<abstract>>             │
  │      PizzaStore              │
  │──────────────────────────────│
  │ + order_pizza(type)          │ ← uses factory method
  │ # create_pizza(type): Pizza  │ ← FACTORY METHOD
  └──────────────────────────────┘
              △          △
  ┌───────────┴──┐  ┌────┴────────────┐
  │ NYPizzaStore │  │ChicagoPizzaStore│
  │──────────────│  │─────────────────│
  │+create_pizza │  │ +create_pizza() │
  └──────────────┘  └─────────────────┘
""",
    pros=[
        "Single Responsibility: product creation in one place.",
        "Open/Closed: add new product types without changing the creator.",
        "Dependency Inversion: creator depends on abstract Product, not concrete.",
    ],
    cons=[
        "Requires a new subclass for each product family.",
        "Can introduce unnecessary complexity for simple creation.",
    ],
    related_patterns=["Abstract Factory", "Template Method", "Prototype"],
)
