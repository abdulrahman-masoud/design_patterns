"""
Composite Pattern — metadata.
Chapter 9: Well-Managed Collections
"""

from models import PatternModel, PatternType

metadata = PatternModel(
    name="Composite",
    type=PatternType.STRUCTURAL,
    head_first_chapter=9,
    intent=(
        "Compose objects into tree structures to represent part-whole "
        "hierarchies. Composite lets clients treat individual objects and "
        "compositions of objects uniformly."
    ),
    motivation=(
        "When building hierarchical structures (menus with sub-menus, "
        "file systems with folders and files), it's unwieldy to treat leaves "
        "and branches differently. Composite defines a common Component "
        "interface so clients can iterate uniformly over both, without "
        "checking is-leaf or is-branch."
    ),
    head_first_example=(
        "Restaurant menu system: MenuComponent is the base. Menu (branch) "
        "holds a list of MenuComponents. MenuItem (leaf) represents a single "
        "dish. A Waitress can call print() on the root Menu and it cascades "
        "through all submenus and items."
    ),
    uml_ascii="""
  ┌──────────────────┐
  │  MenuComponent   │ ← both Menu and MenuItem implement this
  │──────────────────│
  │ + print()        │
  │ + add(component) │
  │ + remove(comp)   │
  │ + get_child(i)   │
  └──────────────────┘
        △       △
  ┌─────┴──┐ ┌──┴──────┐
  │  Menu  │ │MenuItem │
  │────────│ │─────────│
  │children│ │is_veg   │
  │ []     │ │price    │
  └────────┘ └─────────┘
""",
    pros=[
        "Uniformly treats leaf nodes and composites — no type-checking needed.",
        "Easy to add new leaf or composite types.",
        "Recursive composition naturally models trees.",
    ],
    cons=[
        "Hard to enforce constraints on which components can be children.",
        "Common interface may require leaves to implement methods they don't need.",
    ],
    related_patterns=["Iterator", "Decorator", "Visitor"],
)
