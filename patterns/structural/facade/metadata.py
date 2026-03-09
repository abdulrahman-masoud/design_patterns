"""
Facade Pattern — metadata.
Chapter 7: Being Adaptive (paired with Adapter)
"""

from models import PatternModel, PatternType

metadata = PatternModel(
    name="Facade",
    type=PatternType.STRUCTURAL,
    head_first_chapter=7,
    intent=(
        "Provide a simplified interface to a complex subsystem, making the "
        "subsystem easier to use."
    ),
    motivation=(
        "When a subsystem is complex with many moving parts, clients end up "
        "tightly coupled to its internals. A Facade provides one simple "
        "interface that coordinates all the subsystem calls for common use "
        "cases. The subsystem still does the work; the facade just simplifies "
        "access. Principle: 'Principle of Least Knowledge — talk only to your "
        "immediate friends.'"
    ),
    head_first_example=(
        "Home Theater: To watch a movie, a client must turn on Amplifier, "
        "set Tuner, start DVD player, adjust projector, dim lights, etc. "
        "HomeTheaterFacade.watch_movie() hides all that behind a single call."
    ),
    uml_ascii="""
  ┌──────────────────────┐
  │  HomeTheaterFacade   │
  │──────────────────────│
  │ + watch_movie(title) │
  │ + end_movie()        │
  └──────────────────────┘
            │
    ┌───────┼───────────────┐
    ▼       ▼               ▼
  Amplifier DVDPlayer   Projector  ...
""",
    pros=[
        "Simplifies client interface — hides subsystem complexity.",
        "Promotes loose coupling between client and subsystem.",
        "Subsystem can still be accessed directly if needed.",
    ],
    cons=[
        "Risk of becoming a 'god object' if too much logic is added.",
        "Does not prevent direct access to subsystem (just discourages it).",
    ],
    related_patterns=["Adapter", "Mediator", "Singleton"],
)
