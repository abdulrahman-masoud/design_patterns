"""
Observer Pattern — metadata.
Chapter 2: Keeping your Objects in the Know
"""

from models import PatternModel, PatternType

metadata = PatternModel(
    name="Observer",
    type=PatternType.BEHAVIORAL,
    head_first_chapter=2,
    intent=(
        "Define a one-to-many dependency between objects so that when one "
        "object changes state, all its dependents are notified and updated "
        "automatically."
    ),
    motivation=(
        "When the state of one object (the Subject) changes, all objects that "
        "depend on it (Observers) need to be informed. Hard-coding those "
        "dependencies makes the Subject fragile and difficult to extend. "
        "Observer decouples the Subject from its Observers so either side "
        "can vary independently. This follows: 'Program to interfaces, not "
        "implementations' and 'Strive for loosely coupled designs.'"
    ),
    head_first_example=(
        "WeatherData app: WeatherStation publishes temperature, humidity, and "
        "pressure. Multiple displays (CurrentConditionsDisplay, "
        "StatisticsDisplay, ForecastDisplay) register as observers and update "
        "whenever new measurements arrive."
    ),
    uml_ascii="""
  ┌──────────────────┐        ┌──────────────┐
  │   <<interface>>  │        │ <<interface>>│
  │     Subject      │        │   Observer   │
  │──────────────────│        │──────────────│
  │ + register(o)    │        │ + update()   │
  │ + remove(o)      │        └──────────────┘
  │ + notify()       │              △
  └──────────────────┘         ┌───┴────────────┐
           △                   │CurrentConditions│
  ┌────────┴────────┐          │Display          │
  │  WeatherData    │          └─────────────────┘
  │─────────────────│
  │ - observers[]   │
  │─────────────────│
  │ + measurements  │
  │   Changed()     │
  └─────────────────┘
""",
    pros=[
        "Loose coupling: Subject knows nothing about concrete Observers.",
        "Can push or pull data from Subject to Observers.",
        "Supports broadcast communication.",
        "Open/Closed: add new observers without modifying Subject.",
    ],
    cons=[
        "Unexpected updates if observer relationships are complex.",
        "Memory leaks if observers are not properly deregistered.",
        "Order of notification is not guaranteed.",
    ],
    related_patterns=["Mediator", "Singleton", "Strategy"],
    design_principles=[
        "Strive for loosely coupled designs between objects that interact",
    ],
)
