# UI Layer — How to Wire Any UI to the Service API

This directory is the **placeholder** for future UI adapters.

## Design Contract

Your UI should **only import from `services/`**, never from `patterns/` or `models/` directly.

```python
# ✅ Correct — consume via service API
from services import get_all_patterns, get_patterns_by_type, get_pattern, run_demo
from models import PatternType

# ❌ Never do this in UI code
from patterns.behavioral.strategy.implementation import MallardDuck
```

## Available Service Functions

| Function | Returns | Description |
|---|---|---|
| `get_all_patterns()` | `list[PatternModel]` | All 13 patterns sorted by chapter |
| `get_patterns_by_type(PatternType.BEHAVIORAL)` | `list[PatternModel]` | Filter by category |
| `get_pattern("Strategy")` | `PatternModel` | Single pattern by name |
| `run_demo("Observer")` | `DemoResult` | Execute the live demo |
| `search_patterns("factory")` | `list[PatternModel]` | Keyword search |

## PatternModel Fields

```python
pattern.name              # "Strategy"
pattern.type              # PatternType.BEHAVIORAL
pattern.head_first_chapter  # 1
pattern.intent            # one-line summary
pattern.motivation        # full explanation
pattern.head_first_example # book example description
pattern.uml_ascii         # ASCII UML diagram
pattern.pros              # list[str]
pattern.cons              # list[str]
pattern.related_patterns  # list[str]
```

## DemoResult Fields

```python
result.pattern_name  # "Strategy"
result.steps         # list[str] — narrated steps
result.output        # str — the actual demo text output
str(result)          # fully formatted printable string
```

## Possible UI Adapters

| Option | Notes |
|---|---|
| CLI / REPL | Use `rich` for a colourful terminal app |
| Web (Flask/FastAPI) | Expose a REST API; each pattern = endpoint |
| Web (Django) | Template-based pattern browser |
| Desktop (Tkinter / PyQt) | Classic widget UI |
| Mobile (Kivy) | Touch-friendly pattern explorer |
| Frontend SPA | FastAPI backend + React/Vue frontend |

Create a subfolder here for each adapter, e.g. `ui/cli/`, `ui/web/`.
