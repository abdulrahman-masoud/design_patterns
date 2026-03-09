"""
Template Method Pattern — metadata.
Chapter 8: Encapsulating Algorithms
"""

from models import PatternModel, PatternType

metadata = PatternModel(
    name="Template Method",
    type=PatternType.BEHAVIORAL,
    head_first_chapter=8,
    intent=(
        "Define the skeleton of an algorithm in an operation, deferring some "
        "steps to subclasses. Template Method lets subclasses redefine certain "
        "steps of an algorithm without changing the algorithm's structure."
    ),
    motivation=(
        "When you have two or more classes with the same algorithmic structure "
        "but different implementations of certain steps, extract the invariant "
        "parts into a base class and leave the varying steps as abstract methods. "
        "This enforces the 'Hollywood Principle': Don't call us, we'll call you. "
        "Subclasses fill in the blanks, not the framework."
    ),
    head_first_example=(
        "Hot beverage brewing: CaffeineBeverage defines the template method "
        "prepareRecipe() — boilWater(), brew(), pourInCup(), addCondiments(). "
        "Tea and Coffee extend it and override brew() and addCondiments() only."
    ),
    uml_ascii="""
  ┌──────────────────────────────┐
  │      CaffeineBeverage        │
  │──────────────────────────────│
  │ + prepareRecipe() [template] │
  │ + boilWater()                │
  │ + pourInCup()                │
  │ # brew()           [abstract]│
  │ # addCondiments()  [abstract]│
  └──────────────────────────────┘
              △          △
        ┌─────┤          ├─────┐
        │ Tea │          │Coffee│
        └─────┘          └─────┘
""",
    pros=[
        "Code reuse: invariant algorithm skeleton lives in one place.",
        "Hollywood Principle: the framework controls sequencing.",
        "Easy to extend with new variants via subclassing.",
    ],
    cons=[
        "Inheritance coupling — clients depend on base class internals.",
        "Harder to maintain if the template grows many steps.",
        "Liskov violations possible if subclasses override wrongly.",
    ],
    related_patterns=["Strategy", "Factory Method"],
)
