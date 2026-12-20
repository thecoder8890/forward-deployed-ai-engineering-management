# Python & SQL Quick-Start for Java / Spring Boot Developers

This guide maps concepts you already know in Java, Spring Boot, Maven/Gradle, and SQL onto idiomatic Python used throughout Modules 03–10.

## 1. Environment & Dependency Isolation

| Java / Spring Boot | Python Equivalent | Practical Note |
|---|---|---|
| JDK + Maven/Gradle local cache | `python3 -m venv .venv` + `pip` | Always activate `.venv` (`source .venv/bin/activate`) before installing packages so projects do not collide |
| `pom.xml` / `build.gradle` | `requirements.txt` / `pyproject.toml` | Pin major/minor ranges; commit `requirements.txt`, never commit `.venv/` |
| `application.yml` / env vars | `.env` + `os.environ.get(...)` | Never commit `.env`; commit `.env.example` |

## 2. Typing, Dataclasses & Exceptions

Java enforces types at compile time; Python checks them at runtime (or statically via `mypy`/`pyright`). Use type hints and `@dataclass(frozen=True)` like Java `record`s:

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Transaction:
    tx_id: str
    merchant: str
    amount_minor: int
    currency: str
    state: str

    def format_inr(self) -> str:
        if self.amount_minor < 0:
            raise ValueError(f"Negative amount_minor: {self.amount_minor}")
        return f"{self.currency} {self.amount_minor / 100:,.2f}"
```

**Exception handling:** Python uses `try / except SpecificError as exc: / finally:` (no checked exceptions). Always catch specific exceptions (`ValueError`, `KeyError`, `json.JSONDecodeError`), never bare `except:`.

## 3. JSON & CSV Without Boilerplate

Instead of Jackson `ObjectMapper`, Python's standard library provides `json` and `csv`:

```python
import json, pathlib

cases = json.loads(pathlib.Path("shared/data/cases.json").read_text(encoding="utf-8"))
case_42 = next(c for c in cases if c["case_id"] == "CASE-0042")
```

## 4. Tabular Data: `csv` / `pandas` vs. SQL

When datasets fit in memory (thousands to low millions of rows), `pandas` behaves like an in-memory SQL table:

```python
# Optional pandas snippet (if pandas is installed in .venv):
# import pandas as pd
# df = pd.read_csv("shared/data/m03_events.csv")
# summary = df.groupby("state")["amount_minor"].agg(["count", "sum"])
```

In this repository, all core tests use Python's built-in `csv` and `sqlite3` modules so every test runs cleanly without external installs.

## 5. SQL Joins, Aggregation & Window Functions

Suppose you have `cases(case_id, customer_id)` and `events(event_id, case_id, amount_minor, state, event_time)`:

- **Safe join & aggregation:** Aggregate child rows before joining to parent-level metrics to avoid row multiplication (fan-out).
- **Window function (latest event per case):**

```sql
WITH ranked AS (
  SELECT
    event_id,
    case_id,
    state,
    event_time,
    ROW_NUMBER() OVER (PARTITION BY case_id ORDER BY event_time DESC, event_id DESC) AS rn
  FROM events
)
SELECT event_id, case_id, state, event_time
FROM ranked
WHERE rn = 1;
```

Next: complete [exercises.py](./exercises.py) and verify against [solutions.py](./solutions.py).
