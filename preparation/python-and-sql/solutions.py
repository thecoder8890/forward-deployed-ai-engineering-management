"""Worked solutions for the optional Python & SQL bridge."""

from __future__ import annotations

import csv
import json
import pathlib
import sqlite3
from typing import Any


def format_minor_amount(amount_minor: int, currency: str = "INR") -> str:
    if amount_minor < 0:
        raise ValueError(f"amount_minor must be non-negative, got {amount_minor}")
    return f"{currency} {amount_minor / 100:,.2f}"


def load_case_by_id(cases_path: pathlib.Path, case_id: str) -> dict[str, Any]:
    data = json.loads(cases_path.read_text(encoding="utf-8"))
    for item in data:
        if item.get("case_id") == case_id:
            return item
    raise KeyError(f"Case not found: {case_id}")


def summarize_events_sql(events_csv: pathlib.Path) -> dict[str, Any]:
    conn = sqlite3.connect(":memory:")
    try:
        conn.execute(
            """
            CREATE TABLE events (
                event_id TEXT,
                case_id TEXT,
                merchant TEXT,
                amount_minor INTEGER,
                currency TEXT,
                state TEXT,
                event_time TEXT
            )
            """
        )
        valid_states = {"pending", "settled", "reversed"}
        seen: set[str] = set()
        with events_csv.open("r", encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                eid = (row.get("event_id") or "").strip()
                cid = (row.get("case_id") or "").strip()
                amt = int(row["amount_minor"])
                state = (row.get("state") or "").strip()
                if not cid or amt < 0 or state not in valid_states or eid in seen:
                    continue
                seen.add(eid)
                conn.execute(
                    "INSERT INTO events VALUES (?, ?, ?, ?, ?, ?, ?)",
                    (eid, cid, row["merchant"], amt, row["currency"], state, row["event_time"]),
                )

        by_state = {
            row[0]: {"count": row[1], "total_minor": row[2]}
            for row in conn.execute(
                "SELECT state, COUNT(*), SUM(amount_minor) FROM events GROUP BY state ORDER BY state"
            )
        }
        latest_per_case = {
            row[0]: {"event_id": row[1], "state": row[2], "event_time": row[3]}
            for row in conn.execute(
                """
                WITH ranked AS (
                    SELECT case_id, event_id, state, event_time,
                           ROW_NUMBER() OVER (PARTITION BY case_id ORDER BY event_time DESC, event_id DESC) AS rn
                    FROM events
                )
                SELECT case_id, event_id, state, event_time
                FROM ranked
                WHERE rn = 1
                """
            )
        }
        return {"by_state": by_state, "latest_per_case": latest_per_case}
    finally:
        conn.close()


if __name__ == "__main__":
    root = pathlib.Path(__file__).resolve().parents[2]
    print("Formatted CASE-0042 amount:", format_minor_amount(125000))
    print("Loaded case:", load_case_by_id(root / "shared/data/cases.json", "CASE-0042")["case_id"])
    summary = summarize_events_sql(root / "shared/data/m03_events.csv")
    print("By state:", summary["by_state"])
    print("CASE-0042 latest event:", summary["latest_per_case"]["CASE-0042"])
