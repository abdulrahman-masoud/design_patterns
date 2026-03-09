"""
Command Pattern — metadata.
Chapter 6: Encapsulating Invocation
"""

from models import PatternModel, PatternType

metadata = PatternModel(
    name="Command",
    type=PatternType.BEHAVIORAL,
    head_first_chapter=6,
    intent=(
        "Encapsulate a request as an object, thereby letting you parameterize "
        "clients with different requests, queue or log requests, and support "
        "undoable operations."
    ),
    motivation=(
        "When you want to decouple the sender of a request from the object "
        "that carries out the request, wrap the request in a Command object. "
        "The invoker (e.g. a remote control button) fires commands without "
        "knowing anything about what happens. This enables undo, macro commands, "
        "and queuing. Principle: 'Encapsulate what varies.'"
    ),
    head_first_example=(
        "Home Automation Remote Control: Each button slot holds a Command object "
        "(LightOnCommand, StereoOnWithCDCommand, etc.). The RemoteControl "
        "(Invoker) calls execute() on the command; the commands delegate to "
        "the real receivers (Light, Stereo). Undo is supported by calling "
        "undo() on the last executed command."
    ),
    uml_ascii="""
  ┌──────────────┐    ┌──────────────────┐    ┌──────────┐
  │   Invoker    │───>│  <<interface>>   │    │ Receiver │
  │ RemoteControl│    │    Command       │    │  Light   │
  │──────────────│    │──────────────────│    │──────────│
  │ - command    │    │ + execute()      │    │ + on()   │
  │ + press()    │    │ + undo()         │    │ + off()  │
  └──────────────┘    └──────────────────┘    └──────────┘
                               △
                      ┌────────┴───────┐
                      │ LightOnCommand │
                      │────────────────│
                      │ - light: Light │
                      │ + execute()    │
                      │ + undo()       │
                      └────────────────┘
""",
    pros=[
        "Decouples invoker from receiver.",
        "Commands are first-class objects — can be stored, queued, logged.",
        "Easy to add undo/redo support.",
        "Supports macro commands (composite commands).",
    ],
    cons=[
        "Can result in a large number of small Command classes.",
        "Adds indirection that can complicate understanding.",
    ],
    related_patterns=["Composite", "Memento", "Prototype"],
)
