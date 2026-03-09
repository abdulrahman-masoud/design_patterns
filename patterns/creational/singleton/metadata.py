"""
Singleton Pattern — metadata.
Chapter 5: One-of-a-Kind Objects
"""

from models import PatternModel, PatternType

metadata = PatternModel(
    name="Singleton",
    type=PatternType.CREATIONAL,
    head_first_chapter=5,
    intent=(
        "Ensure a class has only one instance, and provide a global point "
        "of access to it."
    ),
    motivation=(
        "Some objects — like a thread pool, a registry, or a logger — must "
        "have exactly one instance shared across the whole application. "
        "Singleton lazily creates that instance on first access and returns "
        "the same object on every subsequent call. In Python, module-level "
        "singletons are idiomatic, but the class-based pattern is common in "
        "other OOP contexts."
    ),
    head_first_example=(
        "ChocolateBoiler: A chocolate factory's boiler should never be "
        "instantiated more than once (filling an already-full boiler is a "
        "disaster). ChocolateBoiler.get_instance() ensures one instance only."
    ),
    uml_ascii="""
  ┌─────────────────────────────────┐
  │          Singleton              │
  │─────────────────────────────────│
  │ - _instance: Singleton = None   │
  │─────────────────────────────────│
  │ + get_instance() -> Singleton   │
  │ + some_business_logic()         │
  └─────────────────────────────────┘
""",
    pros=[
        "Guarantees a single instance — avoids resource conflicts.",
        "Lazy initialization — instance created only when needed.",
        "Global access point is convenient.",
    ],
    cons=[
        "Violates Single Responsibility (manages instance + business logic).",
        "Makes unit testing harder — shared state between tests.",
        "Can hide bad design by encouraging global state.",
    ],
    related_patterns=["Abstract Factory", "Builder", "Prototype", "Facade"],
)
