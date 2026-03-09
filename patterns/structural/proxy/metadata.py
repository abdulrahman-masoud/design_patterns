"""
Proxy Pattern — metadata.
Chapter 11: Controlling Object Access
"""

from models import PatternModel, PatternType

metadata = PatternModel(
    name="Proxy",
    type=PatternType.STRUCTURAL,
    head_first_chapter=11,
    intent=(
        "Provide a surrogate or placeholder for another object to control "
        "access to it."
    ),
    motivation=(
        "Sometimes you want to add an extra layer of control before accessing "
        "a real object: lazy initialization (Virtual Proxy), access control "
        "(Protection Proxy), remote communication (Remote Proxy), or caching "
        "(Caching Proxy). The Proxy implements the same interface as the "
        "RealSubject so clients don't notice the difference."
    ),
    head_first_example=(
        "Gumball Machine Monitor: A remote GumballMachine is accessed over a "
        "network. GumballMachineProxy implements the same interface and "
        "translates method calls into remote invocations (simulated with "
        "Python here)."
    ),
    uml_ascii="""
  ┌──────────────────┐
  │  <<interface>>   │
  │    Subject       │
  │──────────────────│
  │ + request()      │
  └──────────────────┘
       △        △
  ┌────┴────┐ ┌─┴───────────┐
  │  Proxy  │ │ RealSubject │
  │─────────│ │─────────────│
  │ - real  │ │ + request() │
  │ Subject │ └─────────────┘
  │ + request()             │
  │   (control + delegate)  │
  └─────────────────────────┘
""",
    pros=[
        "Controls access to the real object (security, lazy init, logging).",
        "Open/Closed: introduce proxies without changing the real object.",
        "Virtual proxy can delay expensive object creation.",
    ],
    cons=[
        "Adds indirection — may increase response time.",
        "Complex if many proxy types are combined.",
    ],
    related_patterns=["Adapter", "Decorator", "Facade"],
)
