"""
Decorator Pattern — metadata.
Chapter 3: Decorating Objects
"""

from models import PatternModel, PatternType

metadata = PatternModel(
    name="Decorator",
    type=PatternType.STRUCTURAL,
    head_first_chapter=3,
    intent=(
        "Attach additional responsibilities to an object dynamically. "
        "Decorators provide a flexible alternative to subclassing for "
        "extending functionality."
    ),
    motivation=(
        "When subclassing leads to a class explosion (e.g., DarkRoast + "
        "Milk + Mocha + Whip = dozens of subclasses), Decorator lets you "
        "wrap objects at runtime to layer new behavior. Each decorator "
        "wraps a component, adds its own behavior, and delegates to the "
        "wrapped object. Principle: 'Open for extension, closed for modification.'"
    ),
    head_first_example=(
        "Starbuzz Coffee: Beverage is the base component (Espresso, "
        "DarkRoast, HouseBlend). CondimentDecorator subclasses "
        "(Milk, Mocha, Soy, Whip) wrap any Beverage and add their "
        "cost and description, enabling combinations like: "
        "DarkRoast + Mocha + Whip."
    ),
    uml_ascii="""
  ┌──────────────────┐
  │  <<abstract>>    │
  │    Beverage      │<────────────────────────┐
  │──────────────────│                         │
  │ + description    │                         │
  │ + cost(): float  │                         │
  └──────────────────┘                         │
    △            △                             │
  ┌──┴───┐  ┌────┴────────────────┐            │
  │Espres│  │  CondimentDecorator │<>──────────┘
  │so    │  │─────────────────────│
  └──────┘  │ # beverage: Beverage│
            │ + cost(): float     │
            └─────────────────────┘
                     △
           ┌─────────┼────────┐
          Milk      Mocha     Whip
""",
    pros=[
        "Open/Closed Principle: extend objects without modifying them.",
        "More flexible than inheritance — can mix and match at runtime.",
        "Prevents class explosion from subclassing all combinations.",
    ],
    cons=[
        "Many small objects that look alike can be confusing to debug.",
        "Order of wrapping matters and can be error-prone.",
    ],
    related_patterns=["Adapter", "Composite", "Strategy"],
    design_principles=[
        "Open/Closed Principle: extend objects without modifying them.",
        "Strive for loosely coupled designs.",
    ],
)
