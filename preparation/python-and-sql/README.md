# Optional Bridge: Python & SQL for Java Developers

> **Time:** Optional (not counted in the 125-hour core curriculum). Take 3–5 hours if you need it, or skip directly to [Module 01](../../modules/01-fde-foundations-and-client-solutioning/README.md) if you pass the diagnostic below.

## 15-Minute Self-Diagnostic (Skip Criteria)

You can **skip this bridge** if you can answer all five items confidently without searching:

1. Create a Python virtual environment (`python3 -m venv .venv`), activate it, and explain why `venv` isolates dependencies differently from Maven/Gradle `pom.xml`.
2. Write a typed `@dataclass` that converts `amount_minor: int` (`125000`) to `"INR 1,250.00"` and raises `ValueError` on negative amounts.
3. Parse `shared/data/cases.json`, catch `json.JSONDecodeError`, and filter transactions where `state == "pending"`.
4. Explain the difference between an `INNER JOIN` and a `LEFT JOIN`, and why joining `cases` to `transactions` without grouping multiplies `SUM(case_fee)` if you aren't careful.
5. Write a SQL window function using `ROW_NUMBER() OVER (PARTITION BY case_id ORDER BY event_time DESC)` to pick the latest event per dispute case.

If **2 or more** items feel rusty, work through [python-for-java-developers.md](./python-for-java-developers.md), complete [exercises.py](./exercises.py), and compare against [solutions.py](./solutions.py).

## Run Bridge Verification Tests

From the repository root:

```bash
python3 -m unittest discover -s preparation/python-and-sql -p "test_*.py" -v
```
