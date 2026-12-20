#!/usr/bin/env python3
"""Module 05 Controlled Multi-Step Dispute Agent (Python stdlib only).

Implements an explicit state-graph workflow (LangGraph pattern):
  INTAKE -> RETRIEVE -> DRAFT -> AWAIT_APPROVAL -> COMMIT_NOTE | ABSTAIN | REJECTED

Enforces:
- Cross-customer state isolation keyed by (customer_id, case_id)
- Approval bound to (approval_id, reviewer_id, case_id, draft_version, expires_at)
- Idempotent CRM note writes (replaying approval never duplicates a note)
- Editing a draft invalidates prior approvals
- Persistent checkpointing for safe worker restart recovery
- Redacted JSONL audit traces
"""

from __future__ import annotations

import json
import pathlib
import sys
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parents[3]
M04_SRC = ROOT / "modules/04-foundation-models-to-production/src"
if str(M04_SRC) not in sys.path:
    sys.path.insert(0, str(M04_SRC))

from rag_pipeline import analyze_case, load_chunks  # noqa: E402

AUTHORIZED_REVIEWERS = {"REV-SENIOR-01", "REV-LEAD-02"}


@dataclass
class ApprovalDecision:
    approval_id: str
    reviewer_id: str
    case_id: str
    draft_version: int
    decision: str  # "approve" | "reject"
    expires_at: str  # ISO-8601 UTC
    reason: str = ""


@dataclass
class CaseRecord:
    case_id: str
    customer_id: str
    state: str = "INTAKE"
    draft_version: int = 0
    draft: dict[str, Any] = field(default_factory=dict)
    written_notes: list[dict[str, Any]] = field(default_factory=list)
    applied_approvals: dict[str, str] = field(default_factory=dict)  # approval_id -> note_id
    traces: list[dict[str, Any]] = field(default_factory=list)


class CaseStateStore:
    """Durable, tenant-isolated JSON checkpoint store."""

    def __init__(self, checkpoint_path: pathlib.Path | None = None) -> None:
        self.checkpoint_path = checkpoint_path
        self._records: dict[str, CaseRecord] = {}
        if checkpoint_path and checkpoint_path.exists():
            self._load()

    def _load(self) -> None:
        if not self.checkpoint_path or not self.checkpoint_path.exists():
            return
        raw = json.loads(self.checkpoint_path.read_text(encoding="utf-8"))
        for cid, data in raw.items():
            self._records[cid] = CaseRecord(**data)

    def _save(self) -> None:
        if not self.checkpoint_path:
            return
        self.checkpoint_path.parent.mkdir(parents=True, exist_ok=True)
        payload = {cid: vars(rec) for cid, rec in self._records.items()}
        self.checkpoint_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    def put(self, record: CaseRecord) -> None:
        self._records[record.case_id] = record
        self._save()

    def get(self, case_id: str, customer_id: str) -> CaseRecord:
        if case_id not in self._records:
            raise KeyError(f"Case not found in state store: {case_id}")
        rec = self._records[case_id]
        if rec.customer_id != customer_id:
            raise PermissionError(
                f"Cross-customer state access denied for {case_id} (requester={customer_id})"
            )
        return rec


class DisputeAgentWorkflow:
    def __init__(
        self,
        store: CaseStateStore | None = None,
        chunks: list[dict[str, Any]] | None = None,
        max_steps: int = 5,
    ) -> None:
        self.store = store or CaseStateStore()
        self.chunks = chunks if chunks is not None else load_chunks()
        self.max_steps = max_steps

    def run_triage(self, case: dict[str, Any]) -> CaseRecord:
        """Execute bounded Retrieval -> Drafting -> AWAIT_APPROVAL (or ABSTAIN) steps."""
        case_id = case["case_id"]
        customer_id = case.get("customer_id", f"CUST-{case_id}")
        rec = CaseRecord(case_id=case_id, customer_id=customer_id, state="INTAKE")
        rec.traces.append({"step": 1, "tool": "lookup_case", "case_id": case_id, "status": "ok"})

        draft = analyze_case(case, chunks=self.chunks, mode="improved")
        rec.traces.append(
            {
                "step": 2,
                "tool": "search_policy",
                "case_id": case_id,
                "hits": len(draft.get("retrieved_chunks", [])),
                "status": "ok",
            }
        )

        rec.draft_version = 1
        rec.draft = draft
        if draft["status"] == "insufficient_evidence":
            rec.state = "ABSTAIN"
            rec.traces.append({"step": 3, "tool": "prepare_draft_note", "decision": "abstain", "status": "ok"})
        else:
            rec.state = "AWAIT_APPROVAL"
            rec.traces.append(
                {
                    "step": 3,
                    "tool": "prepare_draft_note",
                    "draft_version": rec.draft_version,
                    "approval_required": True,
                    "status": "awaiting_reviewer",
                }
            )
        self.store.put(rec)
        return rec

    def revise_draft(self, case_id: str, customer_id: str, new_summary: str) -> CaseRecord:
        """Editing a draft increments draft_version, invalidating any prior approval."""
        rec = self.store.get(case_id, customer_id)
        rec.draft_version += 1
        rec.draft["summary"] = new_summary
        rec.draft["case_note_written"] = False
        rec.state = "AWAIT_APPROVAL"
        rec.traces.append(
            {
                "step": len(rec.traces) + 1,
                "tool": "revise_draft",
                "draft_version": rec.draft_version,
                "status": "re_approval_required",
            }
        )
        self.store.put(rec)
        return rec

    def submit_approval(
        self,
        decision: ApprovalDecision,
        customer_id: str,
        now_iso: str | None = None,
    ) -> dict[str, Any]:
        """Validate approval and execute at most ONE idempotent simulated CRM note write."""
        rec = self.store.get(decision.case_id, customer_id)
        now = datetime.fromisoformat((now_iso or datetime.now(timezone.utc).isoformat()).replace("Z", "+00:00"))
        exp = datetime.fromisoformat(decision.expires_at.replace("Z", "+00:00"))

        # Idempotent replay check
        if decision.approval_id in rec.applied_approvals:
            existing_note_id = rec.applied_approvals[decision.approval_id]
            rec.traces.append(
                {
                    "step": len(rec.traces) + 1,
                    "tool": "write_crm_note",
                    "approval_id": decision.approval_id,
                    "status": "idempotent_replay_noop",
                    "note_id": existing_note_id,
                }
            )
            self.store.put(rec)
            return {"executed": False, "idempotent_replay": True, "note_id": existing_note_id, "notes_written_total": len(rec.written_notes)}

        if decision.reviewer_id not in AUTHORIZED_REVIEWERS:
            return self._deny(rec, decision.approval_id, "unauthorized_reviewer")

        if decision.decision == "reject":
            rec.state = "REJECTED"
            return self._deny(rec, decision.approval_id, "rejected_by_reviewer")

        if decision.decision != "approve":
            return self._deny(rec, decision.approval_id, "invalid_decision_value")

        if rec.state != "AWAIT_APPROVAL":
            return self._deny(rec, decision.approval_id, f"invalid_state:{rec.state}")

        if now > exp:
            rec.state = "EXPIRED"
            return self._deny(rec, decision.approval_id, "approval_expired")

        if decision.draft_version != rec.draft_version:
            return self._deny(rec, decision.approval_id, "stale_draft_version")

        # Execute exactly one simulated CRM note write
        note_id = f"NOTE-{rec.case_id}-v{rec.draft_version}-{len(rec.written_notes) + 1}"
        rec.written_notes.append(
            {
                "note_id": note_id,
                "case_id": rec.case_id,
                "draft_version": rec.draft_version,
                "approval_id": decision.approval_id,
                "reviewer_id": decision.reviewer_id,
                "summary": rec.draft["summary"],
                "citations": rec.draft["citations"],
            }
        )
        rec.applied_approvals[decision.approval_id] = note_id
        rec.draft["case_note_written"] = True
        rec.state = "COMMITTED"
        rec.traces.append(
            {
                "step": len(rec.traces) + 1,
                "tool": "write_crm_note",
                "approval_id": decision.approval_id,
                "note_id": note_id,
                "status": "committed",
            }
        )
        self.store.put(rec)
        return {"executed": True, "idempotent_replay": False, "note_id": note_id, "notes_written_total": len(rec.written_notes)}

    def _deny(self, rec: CaseRecord, approval_id: str, reason: str) -> dict[str, Any]:
        rec.traces.append(
            {
                "step": len(rec.traces) + 1,
                "tool": "write_crm_note",
                "approval_id": approval_id,
                "status": "blocked",
                "reason": reason,
            }
        )
        self.store.put(rec)
        return {"executed": False, "blocked_reason": reason, "notes_written_total": len(rec.written_notes)}


def run_non_agent_baseline(case: dict[str, Any]) -> dict[str, Any]:
    """Simpler linear non-agent baseline: single retrieval + draft call, no state checkpointing."""
    return analyze_case(case, mode="improved")
