"""
State Pattern — metadata.
Chapter 10: The State of Things
"""

from models import PatternModel, PatternType

metadata = PatternModel(
    name="State",
    type=PatternType.BEHAVIORAL,
    head_first_chapter=10,
    intent=(
        "Allow an object to alter its behavior when its internal state changes. "
        "The object will appear to change its class."
    ),
    motivation=(
        "When an object's behavior depends heavily on its state and must change "
        "at runtime, large conditionals (if/elif chains) become unmanageable. "
        "State moves each state's behavior into a dedicated State class. The "
        "context delegates to the current state object, which transitions are "
        "cleanly handled inside each state class. Closely related to Strategy — "
        "the difference is that State transitions happen automatically."
    ),
    head_first_example=(
        "Gumball Machine: States are NoQuarterState, HasQuarterState, "
        "SoldState, SoldOutState, and WinnerState. Each state class handles "
        "insertQuarter(), ejectQuarter(), turnCrank(), and dispense() actions. "
        "The GumballMachine context holds a reference to the current state."
    ),
    uml_ascii="""
  ┌────────────────────┐      ┌──────────────────┐
  │   GumballMachine   │<>────│  <<interface>>   │
  │────────────────────│      │      State       │
  │ - state: State     │      │──────────────────│
  │────────────────────│      │ + insert_quarter()│
  │ + insert_quarter() │      │ + eject_quarter() │
  │ + turn_crank()     │      │ + turn_crank()   │
  └────────────────────┘      │ + dispense()     │
                              └──────────────────┘
                                       △
              ┌────────────┬───────────┴──────────────┐
       ┌──────┴───┐ ┌──────┴───┐ ┌──────────┐ ┌──────┴────┐
       │NoQuarter │ │HasQuarter│ │ SoldState│ │SoldOutState│
       └──────────┘ └──────────┘ └──────────┘ └───────────┘
""",
    pros=[
        "Eliminates complex state-based conditionals.",
        "State transitions are explicit and easy to trace.",
        "Open/Closed: add new states without modifying context.",
        "Each state class is small and focused.",
    ],
    cons=[
        "Many small state classes can be hard to navigate.",
        "State transitions distributed across state classes can be hard to follow.",
    ],
    related_patterns=["Strategy", "Singleton"],
)
