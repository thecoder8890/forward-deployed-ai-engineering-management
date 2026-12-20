"""Unit tests for Module 03 ETL reconciliation, idempotency, PII redaction, and version retention."""

from __future__ import annotations

import pathlib
import sys
import unittest

MOD_SRC = pathlib.Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(MOD_SRC))
from pipeline import run_pipeline  # noqa: E402


class DataLayerPipelineTests(unittest.TestCase):
    def test_reconciliation_30_equals_24_plus_3_plus_3(self) -> None:
        res = run_pipeline(write_outputs=False)
        rec = res["quality_report"]["events_reconciliation"]
        self.assertEqual(rec["input_rows"], 30)
        self.assertEqual(rec["accepted"], 24)
        self.assertEqual(rec["duplicates"], 3)
        self.assertEqual(rec["rejected"], 3)
        self.assertTrue(res["quality_report"]["pii_redaction_verified"])

    def test_idempotent_rerun_produces_identical_chunks(self) -> None:
        first = run_pipeline(write_outputs=False)["section_chunks"]
        second = run_pipeline(write_outputs=False)["section_chunks"]
        self.assertEqual([c["chunk_id"] for c in first], [c["chunk_id"] for c in second])
        self.assertEqual(len(first), len(set(c["chunk_id"] for c in first)))

    def test_historical_policy_version_retained(self) -> None:
        chunks = run_pipeline(write_outputs=False)["section_chunks"]
        versions = {(c["policy_id"], c["version"], c["section"]) for c in chunks}
        self.assertIn(("POL-DEMO", 1, "4.2"), versions)
        self.assertIn(("POL-DEMO", 2, "4.2"), versions)


if __name__ == "__main__":
    unittest.main()
