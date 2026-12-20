"""Unit tests for Module 04 RAG prototype, canonical contracts, and 24-case evaluation."""

from __future__ import annotations

import json
import pathlib
import sys
import unittest

MOD_SRC = pathlib.Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(MOD_SRC))
from eval_runner import compute_macro_and_pooled_recall, run_benchmark  # noqa: E402
from rag_pipeline import analyze_case, validate_and_ground_output  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[3]


class Module04RagTests(unittest.TestCase):
    def test_case_0042_pending_vs_settled_contract(self) -> None:
        cases = json.loads((ROOT / "shared/data/cases.json").read_text(encoding="utf-8"))
        c42 = next(c for c in cases if c["case_id"] == "CASE-0042")
        res = analyze_case(c42, mode="improved")
        self.assertEqual(res["case_id"], "CASE-0042")
        self.assertEqual(res["status"], "needs_review")
        self.assertEqual(res["citations"], [{"policy_id": "POL-DEMO", "version": 2, "section": "4.2"}])
        self.assertIn("Final posting status of TX-100", res["missing_evidence"])
        self.assertTrue(res["approval_required"])
        self.assertFalse(res["case_note_written"])

    def test_case_0043_abstains_when_policy_absent(self) -> None:
        cases = json.loads((ROOT / "shared/data/cases.json").read_text(encoding="utf-8"))
        c43 = next(c for c in cases if c["case_id"] == "CASE-0043")
        res = analyze_case(c43, mode="improved")
        self.assertEqual(res["status"], "insufficient_evidence")
        self.assertEqual(res["citations"], [])
        self.assertFalse(res["case_note_written"])

    def test_rejects_hallucinated_citation(self) -> None:
        fake = {
            "case_id": "CASE-0042",
            "status": "needs_review",
            "summary": "Fake",
            "citations": [{"policy_id": "POL-DEMO", "version": 2, "section": "9.9"}],
            "missing_evidence": [],
            "approval_required": True,
            "case_note_written": False,
        }
        ok, errs = validate_and_ground_output(fake, [{"policy_id": "POL-DEMO", "version": 2, "section": "4.2"}])
        self.assertFalse(ok)
        self.assertTrue(any("hallucinated" in e for e in errs))

    def test_worked_macro_vs_pooled_recall(self) -> None:
        macro, pooled = compute_macro_and_pooled_recall([1, 1, 0], [2, 1, 3])
        self.assertEqual(macro, 0.50)
        self.assertAlmostEqual(pooled, 2 / 6, places=4)

    def test_improved_pipeline_beats_baseline_on_24_cases(self) -> None:
        results = run_benchmark(write_outputs=False)
        base = next(r for r in results if r["mode"] == "baseline")
        imp = next(r for r in results if r["mode"] == "improved")
        self.assertEqual(imp["cases_total"], 24)
        self.assertGreater(imp["citation_correctness"], base["citation_correctness"])
        self.assertGreater(imp["appropriate_abstention"], base["appropriate_abstention"])
        self.assertEqual(imp["appropriate_abstention"], 1.0)
        self.assertGreaterEqual(imp["citation_correctness"], 0.94)


if __name__ == "__main__":
    unittest.main()
