"""Unit tests validating canonical payloads against Module 02 integration-contract.json."""

from __future__ import annotations

import json
import pathlib
import sys
import unittest

MOD_SRC = pathlib.Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(MOD_SRC))
from validate_contract import validate_analyze_request, validate_draft_response  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[3]


class ContractValidationTests(unittest.TestCase):
    def test_canonical_cases_pass_request_validation(self) -> None:
        cases = json.loads((ROOT / "shared/data/cases.json").read_text(encoding="utf-8"))
        for case in cases:
            errors = validate_analyze_request(case, {"X-Correlation-Id": f"corr-{case['case_id']}"})
            self.assertEqual(errors, [], f"Unexpected errors for {case['case_id']}: {errors}")

    def test_rejects_negative_amount_and_missing_correlation_id(self) -> None:
        bad = {
            "case_id": "CASE-BAD",
            "as_of": "2026-03-15",
            "question": "Test",
            "transactions": [{"id": "T1", "merchant": "M", "amount_minor": -100, "currency": "INR", "state": "settled"}],
        }
        errors = validate_analyze_request(bad, {})
        self.assertTrue(any("X-Correlation-Id" in e for e in errors))
        self.assertTrue(any("amount_minor" in e for e in errors))

    def test_expected_draft_response_validates(self) -> None:
        draft = {
            "case_id": "CASE-0042",
            "status": "needs_review",
            "summary": "One entry is pending and one is settled.",
            "citations": [{"policy_id": "POL-DEMO", "version": 2, "section": "4.2"}],
            "missing_evidence": ["Final posting status of TX-100"],
            "approval_required": True,
            "case_note_written": False,
        }
        self.assertEqual(validate_draft_response(draft), [])


if __name__ == "__main__":
    unittest.main()
