"""
Iterator Pattern — metadata.
Chapter 9: Well-Managed Collections
"""

from models import PatternModel, PatternType

metadata = PatternModel(
    name="Iterator",
    type=PatternType.BEHAVIORAL,
    head_first_chapter=9,
    intent=(
        "Provide a way to sequentially access the elements of an aggregate "
        "object without exposing its underlying representation."
    ),
    motivation=(
        "When you have different collection types (lists, arrays, dictionaries) "
        "and want to iterate over them uniformly, the Iterator pattern wraps "
        "each collection's traversal logic in an iterator object. Clients loop "
        "with a standard interface (has_next / next) without caring whether "
        "the underlying store is a list, a hash table, or a tree. "
        "Principle: 'A class should have only one reason to change.'"
    ),
    head_first_example=(
        "Two restaurant menus: DinnerMenu stores items in a list, "
        "BreakfastMenu stores them in a dict. A Waitress loops over both "
        "using a unified Iterator, printing all items without knowing "
        "the underlying data structure."
    ),
    uml_ascii="""
  ┌──────────────────┐      ┌──────────────────┐
  │  <<interface>>   │      │  <<interface>>   │
  │     Iterable     │      │    Iterator      │
  │──────────────────│      │──────────────────│
  │ + create_iter()  │      │ + has_next()     │
  └──────────────────┘      │ + next()         │
          △                 └──────────────────┘
   ┌──────┴───────┐                 △
   │  DinnerMenu  │         ┌───────┴──────┐
   │──────────────│         │DinnerMenuIter│
   │ - items[]    │         │──────────────│
   │ + create_iter│         │ + has_next() │
   └──────────────┘         │ + next()     │
                            └──────────────┘
""",
    pros=[
        "Single Responsibility: iteration logic removed from collection class.",
        "Open/Closed: add new iterator types without changing collection.",
        "Uniform interface across different collection types.",
    ],
    cons=[
        "Overkill for simple collections — Python's for-loop already handles this.",
        "State management in iterators can be tricky.",
    ],
    related_patterns=["Composite", "Factory Method", "Memento"],
)
