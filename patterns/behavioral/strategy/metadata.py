"""
Strategy Pattern — metadata for the Head First Design Patterns app.
Chapter 1: Welcome to Design Patterns
"""

from models import PatternModel, PatternType

metadata = PatternModel(
    name="Strategy",
    type=PatternType.BEHAVIORAL,
    head_first_chapter=1,
    intent=(
        "Define a family of algorithms, encapsulate each one, and make them "
        "interchangeable. Strategy lets the algorithm vary independently from "
        "clients that use it."
    ),
    motivation=(
        "When you have a class whose behavior can vary at runtime — like a Duck "
        "that can fly in different ways depending on its type — hard-coding the "
        "behavior leads to code duplication and fragile inheritance. "
        "The Strategy pattern pulls the varying behavior out into its own class "
        "hierarchy and composes it into the context object. This follows the "
        "design principle: 'Favor composition over inheritance.'"
    ),
    head_first_example=(
        "SimUDuck app: Different Duck subclasses (MallardDuck, RubberDuck, "
        "DecoyDuck) each get a FlyBehavior and a QuackBehavior injected at "
        "runtime. FlyBehaviors include FlyWithWings and FlyNoWay; "
        "QuackBehaviors include Quack, Squeak, and MuteQuack."
    ),
    uml_ascii="""
  ┌─────────────┐      ┌─────────────────┐
  │    Duck     │<>────│  FlyBehavior    │
  │─────────────│      │─────────────────│
  │ fly_behavior│      │ + fly()         │
  │ quack_behav │<>┐   └─────────────────┘
  │─────────────│  │         △       △
  │ + perform() │  │   ┌─────┴─┐  ┌──┴─────┐
  └─────────────┘  │   │FlyWith│  │FlyNoWay│
        △          │   │ Wings │  │        │
   ┌────┴────┐     │   └───────┘  └────────┘
   │Mallard  │     │   ┌─────────────────┐
   │Duck     │     └──>│ QuackBehavior   │
   └─────────┘         │─────────────────│
                       │ + quack()       │
                       └─────────────────┘
                             △       △
                       ┌─────┴─┐  ┌──┴─────┐
                       │ Quack │  │ Mute   │
                       └───────┘  └────────┘
""",
    pros=[
        "Open/Closed Principle: add new strategies without changing the context.",
        "Eliminates conditional statements that select behavior.",
        "Behavior can be switched at runtime.",
        "Promotes composition over inheritance.",
    ],
    cons=[
        "Clients must be aware of different strategies.",
        "Increases number of objects if many strategies are defined.",
    ],
    related_patterns=["State", "Template Method", "Decorator"],
    design_principles=[
        "Define the aspects of the program that varies and seperate them from what stays the same",
        "Program to interface not an implementation",
        "Favor Composition over inheritance",
    ],
)
