# Design Patterns — Head First

> A fully self-contained Python app for learning all **13 design patterns** from the *Head First Design Patterns* book — with working demos, rich metadata, and a clean **UI-agnostic architecture**.

---

## Project Structure

```
design_patterns/
├── models/              # Shared data models (PatternModel, DemoResult)
├── services/            # Public API — the only layer your UI should call
├── patterns/
│   ├── creational/      # Singleton · Factory Method · Abstract Factory
│   ├── structural/      # Decorator · Adapter · Facade · Composite · Proxy
│   └── behavioral/      # Strategy · Observer · Command · Template Method
│                        # Iterator · State
├── tests/               # pytest test suite
├── ui/                  # Placeholder — wire any UI here
├── requirements.txt
└── README.md
```

Each pattern folder contains:

| File | Purpose |
|---|---|
| `metadata.py` | Pattern name, intent, motivation, HF example, UML, pros/cons |
| `implementation.py` | Pure Python implementation (the actual pattern) |
| `demo.py` | `run_demo() → DemoResult` — a live narrated demo |
| `__init__.py` | Exports `metadata` and `run_demo` |

---

## Quick Start

```bash
# Activate virtual environment
venv\Scripts\activate

# Run tests
python -m pytest tests/ -v

# Quick smoke test
python -c "
from services import get_all_patterns, run_demo
patterns = get_all_patterns()
print(f'{len(patterns)} patterns loaded')
for p in patterns:
    print(f'  {p}')
"

# Run a specific demo
python -c "
from services import run_demo
result = run_demo('Strategy')
print(result)
"
```

---

## Patterns Covered

| # | Pattern | Category | HF Chapter |
|---|---|---|---|
| 1 | Strategy | Behavioral | Ch. 1 |
| 2 | Observer | Behavioral | Ch. 2 |
| 3 | Decorator | Structural | Ch. 3 |
| 4 | Factory Method | Creational | Ch. 4 |
| 5 | Abstract Factory | Creational | Ch. 4 |
| 6 | Singleton | Creational | Ch. 5 |
| 7 | Command | Behavioral | Ch. 6 |
| 8 | Adapter | Structural | Ch. 7 |
| 9 | Facade | Structural | Ch. 7 |
| 10 | Template Method | Behavioral | Ch. 8 |
| 11 | Iterator | Behavioral | Ch. 9 |
| 12 | Composite | Structural | Ch. 9 |
| 13 | State | Behavioral | Ch. 10 |
| 14 | Proxy | Structural | Ch. 11 |

---

## Architecture Principles

- **Zero UI coupling** — `patterns/` and `services/` have no UI imports.
- **Single entry point** — any UI calls `services/pattern_service.py` only.
- **Self-contained patterns** — each pattern can be imported and tested individually.
- **Book-faithful** — every demo uses the exact same example from the HF book.

---

## Adding a New Pattern

1. Create `patterns/<category>/<pattern_name>/`
2. Add `metadata.py`, `implementation.py`, `demo.py`, `__init__.py`
3. Import it in `services/pattern_registry.py` — nothing else changes.

---

## Adding a UI

See `ui/README.md` for the full service API contract and a list of UI adapter options (CLI, Flask, FastAPI, tkinter, Kivy, etc.).
