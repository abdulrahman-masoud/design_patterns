"""
Abstract Factory Pattern — metadata.
Chapter 4: Baking with OO Goodness (second half)
"""

from models import PatternModel, PatternType

metadata = PatternModel(
    name="Abstract Factory",
    type=PatternType.CREATIONAL,
    head_first_chapter=4,
    intent=(
        "Provide an interface for creating families of related or dependent "
        "objects without specifying their concrete classes."
    ),
    motivation=(
        "When a system must be independent of how its products are created "
        "and must work with multiple families of products (e.g., NY-style "
        "vs. Chicago-style ingredients), Abstract Factory groups related "
        "factory methods under one interface. This ensures that only "
        "compatible products are used together."
    ),
    head_first_example=(
        "Pizza Ingredient Factory: PizzaIngredientFactory interface defines "
        "create_dough(), create_sauce(), create_cheese(), etc. "
        "NYPizzaIngredientFactory and ChicagoPizzaIngredientFactory implement "
        "these with region-specific ingredients. Pizzas use whichever factory "
        "they're given without knowing its concrete type."
    ),
    uml_ascii="""
  ┌──────────────────────────────────┐
  │  <<interface>>                   │
  │  PizzaIngredientFactory          │
  │──────────────────────────────────│
  │ + create_dough(): Dough          │
  │ + create_sauce(): Sauce          │
  │ + create_cheese(): Cheese        │
  └──────────────────────────────────┘
              △                  △
  ┌───────────┴──────┐  ┌────────┴──────────────┐
  │NYPizzaIngredient │  │ChicagoPizzaIngredient  │
  │Factory           │  │Factory                 │
  └──────────────────┘  └────────────────────────┘
""",
    pros=[
        "Guarantees compatibility between products of the same family.",
        "Promotes consistency — swap entire product family in one place.",
        "Open/Closed: add new families without changing client code.",
    ],
    cons=[
        "Adding new product types requires changing factory interface + all implementations.",
        "More complex than Factory Method.",
    ],
    related_patterns=["Factory Method", "Prototype", "Singleton"],
)
