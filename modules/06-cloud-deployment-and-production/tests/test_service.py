#!/usr/bin/env python3
"""Unit and in-process HTTP router tests for Module 06 service and rollback rehearsal."""

from __future__ import annotations

import json
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[3]
M06_SRC = ROOT / "modules/06-cloud-deployment-and-production/src"
if str(M06_SRC) not in sys.path:
    sys.path.insert(0, str(M06_SRC))

from rollback_rehearsal import run_rehearsal  # noqa: E402
from service import build_runtime, dispatch_http  # noqa: E402


class TestProductionService(unittest.TestCase):
    def setUp(self) -> None:
        self.runtime = build_runtime()
        self.cases = json.loads((ROOT / "shared/data/cases.json").read_text(encoding="utf-8"))

    def test_health_and_readiness_probes(self) -> None:
        status_h, hdrs_h, body_h = dispatch_http(self.runtime, "GET", "/healthz", headers={"X-Correlation-Id": "probe-h"})
        self.assertEqual(status_h, 200)
        self.assertEqual(body_h["status"], "alive")
        self.assertEqual(hdrs_h["X-Correlation-Id"], "probe-h")

        status_r, _, body_r = dispatch_http(self.runtime, "GET", "/readyz", headers={"X-Correlation-Id": "probe-r"})
        self.assertEqual(status_r, 200)
        self.assertTrue(body_r["ready"])
        self.assertGreaterEqual(body_r["chunks_loaded"], 1)

    def test_analyze_and_approve_case_0042_and_pii_log_redaction(self) -> None:
        case_42 = dict(next(c for c in self.cases if c["case_id"] == "CASE-0042"))
        case_42["question"] = case_42["question"] + " Contact user@meridian-demo.example"
        status, hdrs, body = dispatch_http(
            self.runtime,
            "POST",
            "/v1/disputes/analyze",
            body=case_42,
            headers={"X-Correlation-Id": "corr-42"},
        )
        self.assertEqual(status, 200)
        self.assertEqual(hdrs["X-Correlation-Id"], "corr-42")
        self.assertEqual(body["result"]["status"], "needs_review")
        self.assertFalse(body["result"]["case_note_written"])

        log_blob = json.dumps(self.runtime.logs)
        self.assertNotIn("user@meridian-demo.example", log_blob)
        self.assertIn("[REDACTED_EMAIL]", log_blob)

        approve_payload = {
            "approval_id": "APR-HTTP-42",
            "reviewer_id": "REV-SENIOR-01",
            "case_id": "CASE-0042",
            "customer_id": case_42["customer_id"],
            "draft_version": 1,
            "decision": "approve",
            "expires_at": "2026-03-20T00:00:00Z",
            "now_iso": "2026-03-15T12:00:00Z",
        }
        st_a, _, body_a = dispatch_http(
            self.runtime,
            "POST",
            "/v1/disputes/approve",
            body=approve_payload,
            headers={"X-Correlation-Id": "corr-apr"},
        )
        self.assertEqual(st_a, 200)
        self.assertTrue(body_a["executed"])
        self.assertEqual(body_a["notes_written_total"], 1)

    def test_analyze_case_0043_abstains_and_increments_metric(self) -> None:
        case_43 = next(c for c in self.cases if c["case_id"] == "CASE-0043")
        status, _, body = dispatch_http(
            self.runtime,
            "POST",
            "/v1/disputes/analyze",
            body=case_43,
            headers={"X-Correlation-Id": "corr-43"},
        )
        self.assertEqual(status, 200)
        self.assertEqual(body["result"]["status"], "insufficient_evidence")
        self.assertEqual(body["result"]["citations"], [])

        st_m, _, metrics = dispatch_http(self.runtime, "GET", "/metrics")
        self.assertEqual(st_m, 200)
        self.assertEqual(metrics["abstentions_total"], 1)

    def test_rollback_rehearsal_passes(self) -> None:
        result = run_rehearsal(write_evidence=False)
        self.assertTrue(result["passed"])
        self.assertTrue(result["rollback_triggered"])
        self.assertEqual(result["steps"][0]["ready_status"], 200)
        self.assertEqual(result["steps"][1]["ready_status"], 503)
        self.assertEqual(result["steps"][2]["ready_status"], 200)


if __name__ == "__main__":
    unittest.main()
