"""
Adapter Pattern — metadata.
Chapter 7: Being Adaptive
"""

from models import PatternModel, PatternType

metadata = PatternModel(
    name="Adapter",
    type=PatternType.STRUCTURAL,
    head_first_chapter=7,
    intent=(
        "Convert the interface of a class into another interface that clients "
        "expect. Adapter lets classes work together that couldn't otherwise "
        "because of incompatible interfaces."
    ),
    motivation=(
        "When you have an existing class whose interface doesn't match what "
        "a client expects, rather than modifying the existing class (breaking "
        "open code), you wrap it in an Adapter that translates calls. "
        "This is like a power socket adapter in the real world. "
        "Principle: 'Program to an interface, not an implementation.'"
    ),
    head_first_example=(
        "Duck & Turkey adapter: A Turkey doesn't quack or fly like a Duck. "
        "TurkeyAdapter wraps a Turkey and implements the Duck interface. "
        "Clients that expect a Duck can now use a TurkeyAdapter transparently."
    ),
    uml_ascii="""
  ┌──────────────────┐     ┌──────────────────┐
  │  <<interface>>   │     │  <<interface>>   │
  │      Duck        │     │     Turkey       │
  │──────────────────│     │──────────────────│
  │ + quack()        │     │ + gobble()       │
  │ + fly()          │     │ + fly()          │
  └──────────────────┘     └──────────────────┘
          △                         △
  ┌───────┴───────────┐    ┌────────┘
  │   TurkeyAdapter   │<>──│WildTurkey│
  │───────────────────│    └──────────┘
  │ - turkey: Turkey  │
  │ + quack() → gobble│
  │ + fly() x5 times  │
  └───────────────────┘
""",
    pros=[
        "Single Responsibility: conversion logic in the adapter only.",
        "Open/Closed: add new adapters without changing client or adaptee.",
        "Works with legacy or third-party code you can't modify.",
    ],
    cons=[
        "Code complexity increases with many adapters.",
        "Sometimes easier to refactor the adaptee directly.",
    ],
    related_patterns=["Bridge", "Decorator", "Proxy", "Facade"],
)
