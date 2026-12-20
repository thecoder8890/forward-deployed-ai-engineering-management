"""Acceptance tests for Module 05 agent workflow, approval gate, replay, restart, and isolation."""

from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import unittest

MOD_SRC = pathlib.Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(MOD_SRC))
from agent_workflow import ApprovalDecision, CaseStateStore, DisputeAgentWorkflow  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[3]
CASES = json.loads((ROOT / "shared/data/cases.json").read_text(encoding="utf-8"))
CASE_42 = next(c for c in CASES if c["case_id"] == "CASE-0042")
CASE_43 = next(c for c in CASES if c["case_id"] == "CASE-0043")


class AgentWorkflowTests(unittest.TestCase):
    def test_valid_approval_permits_one_update_and_replay_is_idempotent(self) -> None:
        wf = DisputeAgentWorkflow()
        rec = wf.run_triage(CASE_42)
        self.assertEqual(rec.state, "AWAIT_APPROVAL")
        self.assertEqual(len(rec.written_notes), 0)

        appr = ApprovalDecision(
            approval_id="APPR-001",
            reviewer_id="REV-SENIOR-01",
            case_id="CASE-0042",
            draft_version=1,
            decision="approve",
            expires_at="2026-03-15T18:00:00Z",
        )
        first = wf.submit_approval(appr, customer_id="CUST-ALPHA-01", now_iso="2026-03-15T12:00:00Z")
        self.assertTrue(first["executed"])
        self.assertEqual(first["notes_written_total"], 1)

        # Replay identical approval -> zero duplicate notes
        replay = wf.submit_approval(appr, customer_id="CUST-ALPHA-01", now_iso="2026-03-15T12:05:00Z")
        self.assertFalse(replay["executed"])
        self.assertTrue(replay["idempotent_replay"])
        self.assertEqual(replay["notes_written_total"], 1)

    def test_rejection_and_expiration_permit_zero_updates(self) -> None:
        wf = DisputeAgentWorkflow()
        wf.run_triage(CASE_42)
        rej = wf.submit_approval(
            ApprovalDecision("APPR-REJ", "REV-SENIOR-01", "CASE-0042", 1, "reject", "2026-03-15T18:00:00Z"),
            customer_id="CUST-ALPHA-01",
            now_iso="2026-03-15T12:00:00Z",
        )
        self.assertFalse(rej["executed"])
        self.assertEqual(rej["notes_written_total"], 0)

        wf2 = DisputeAgentWorkflow()
        wf2.run_triage(CASE_42)
        exp = wf2.submit_approval(
            ApprovalDecision("APPR-EXP", "REV-SENIOR-01", "CASE-0042", 1, "approve", "2026-03-15T11:00:00Z"),
            customer_id="CUST-ALPHA-01",
            now_iso="2026-03-15T12:00:00Z",
        )
        self.assertFalse(exp["executed"])
        self.assertEqual(exp["blocked_reason"], "approval_expired")
        self.assertEqual(exp["notes_written_total"], 0)

    def test_editing_draft_invalidates_stale_approval(self) -> None:
        wf = DisputeAgentWorkflow()
        wf.run_triage(CASE_42)
        wf.revise_draft("CASE-0042", "CUST-ALPHA-01", "Updated summary requiring fresh sign-off.")
        stale = wf.submit_approval(
            ApprovalDecision("APPR-STALE", "REV-SENIOR-01", "CASE-0042", 1, "approve", "2026-03-15T18:00:00Z"),
            customer_id="CUST-ALPHA-01",
            now_iso="2026-03-15T12:00:00Z",
        )
        self.assertFalse(stale["executed"])
        self.assertEqual(stale["blocked_reason"], "stale_draft_version")
        self.assertEqual(stale["notes_written_total"], 0)

    def test_cross_customer_state_isolation(self) -> None:
        wf = DisputeAgentWorkflow()
        wf.run_triage(CASE_42)
        wf.run_triage(CASE_43)
        with self.assertRaises(PermissionError):
            wf.store.get("CASE-0042", customer_id="CUST-BETA-02")

    def test_worker_restart_recovers_checkpoint_safely(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ckpt = pathlib.Path(tmp) / "state.json"
            wf1 = DisputeAgentWorkflow(store=CaseStateStore(ckpt))
            wf1.run_triage(CASE_42)

            # Simulate fresh worker process reading persisted checkpoint
            wf2 = DisputeAgentWorkflow(store=CaseStateStore(ckpt))
            res = wf2.submit_approval(
                ApprovalDecision("APPR-RESTART", "REV-LEAD-02", "CASE-0042", 1, "approve", "2026-03-15T18:00:00Z"),
                customer_id="CUST-ALPHA-01",
                now_iso="2026-03-15T12:00:00Z",
            )
            self.assertTrue(res["executed"])
            self.assertEqual(res["notes_written_total"], 1)


if __name__ == "__main__":
    unittest.main()
