"""Unit tests for the optional Python & SQL bridge solutions."""

from __future__ import annotations

import pathlib
import unittest

from solutions import format_minor_amount, load_case_by_id, summarize_events_sql

ROOT = pathlib.Path(__file__).resolve().parents[2]


class BridgeSolutionTests(unittest.TestCase):
    def test_format_minor_amount(self) -> None:
        self.assertEqual(format_minor_amount(125000, "INR"), "INR 1,250.00")
        with self.assertRaises(ValueError):
            format_minor_amount(-1, "INR")

    def test_load_case_by_id(self) -> None:
        case = load_case_by_id(ROOT / "shared/data/cases.json", "CASE-0042")
        self.assertEqual(len(case["transactions"]), 2)
        with self.assertRaises(KeyError):
            load_case_by_id(ROOT / "shared/data/cases.json", "CASE-9999")

    def test_summarize_events_sql(self) -> None:
        summary = summarize_events_sql(ROOT / "shared/data/m03_events.csv")
        total_valid = sum(v["count"] for v in summary["by_state"].values())
        self.assertEqual(total_valid, 24)
        self.assertEqual(summary["latest_per_case"]["CASE-0042"]["event_id"], "EVT-002")
        self.assertEqual(summary["latest_per_case"]["CASE-0042"]["state"], "settled")


if __name__ == "__main__":
    unittest.main()
