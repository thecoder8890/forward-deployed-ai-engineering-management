"""Starter exercises for the optional Python & SQL bridge.

Run after implementing:
    python3 -m unittest discover -s preparation/python-and-sql -p "test_*.py" -v
Compare your implementation with solutions.py when done.
"""

from __future__ import annotations

import pathlib
from typing import Any


def format_minor_amount(amount_minor: int, currency: str = "INR") -> str:
    """Convert minor units (e.g. 125000) into 'INR 1,250.00'. Raise ValueError if negative."""
    raise NotImplementedError("Implement minor-unit formatting with negative check")


def load_case_by_id(cases_path: pathlib.Path, case_id: str) -> dict[str, Any]:
    """Load JSON cases and return the matching case dict, or raise KeyError if absent."""
    raise NotImplementedError("Implement JSON loading and lookup")


def summarize_events_sql(events_csv: pathlib.Path) -> dict[str, Any]:
    """Load valid events into SQLite, compute count/sum by state, and latest event per case via window function."""
    raise NotImplementedError("Implement SQLite aggregation and ROW_NUMBER() window query")
