# L05 — Human-in-the-Loop (HITL) Approval, Draft Invalidation & Idempotency

## Client Decision

Meridian's Compliance Officer warns: *"What happens if a reviewer double-clicks Approve, approves an outdated draft after an analyst edited it, or tries to approve a request 3 days after it expired?"* Every one of these edge cases must fail safely.

## Terminology & First Principles

A production HITL approval token (`ApprovalDecision`) must bind **six fields**:
1. `approval_id` — unique idempotency key (`APR-DEMO-0042`).
2. `reviewer_id` — must belong to `AUTHORIZED_REVIEWERS` (`REV-SENIOR-01`, `REV-LEAD-02`).
3. `case_id` — exact case bound to the approval.
4. `draft_version` — optimistic-locking integer (`1`, `2`, ...); editing a draft increments `draft_version`, automatically invalidating stale approvals!
5. `decision` — `"approve"` or `"reject"`.
6. `expires_at` — ISO-8601 UTC deadline (`now > expires_at` fails closed with `approval_expired`).

*Java / Spring Boot Parallel:* Identical to JPA `@Version` optimistic locking combined with an `idempotency_keys` unique constraint table in PostgreSQL.

### HITL Approval Verification & Idempotency Sequence

```mermaid
flowchart TD
    SUB["submit_approval(ApprovalDecision)"] --> C1{"approval_id already in<br/>applied_approvals?"}
    C1 -->|"Yes (Double-Click / Retry)"| IDEM["Idempotent Replay No-Op<br/>(Return existing note_id; 0 new writes)"]
    C1 -->|"No"| C2{"reviewer_id in<br/>AUTHORIZED_REVIEWERS?"}
    C2 -->|"No"| D1["BLOCK: unauthorized_reviewer"]
    C2 -->|"Yes"| C3{"decision == 'reject'?"}
    C3 -->|"Yes"| D2["State = REJECTED (0 writes)"]
    C3 -->|"No ('approve')"| C4{"now <= expires_at AND<br/>draft_version == rec.draft_version?"}
    C4 -->|"No"| D3["BLOCK: approval_expired or stale_draft_version"]
    C4 -->|"Yes"| COMMIT["Commit 1 Simulated CRM Note<br/>Record applied_approvals[approval_id]<br/>State = COMMITTED"]
```

## Worked Example — Four Edge Cases Verified in `tests/test_agent_workflow.py`

1. **Valid Approval + Double-Click Replay:** First call writes `NOTE-CASE-0042-v1-1` (`notes_written_total == 1`); second call with the exact same `approval_id` returns `idempotent_replay: true` and keeps `notes_written_total == 1`.
2. **Draft Edited Mid-Review:** Analyst calls `revise_draft()` (`draft_version` `1 → 2`). A stale approval carrying `draft_version=1` is rejected (`stale_draft_version`).
3. **Expired Approval:** `now > expires_at` transitions state to `EXPIRED` with `0` notes written.
4. **Reviewer Rejection:** `decision="reject"` transitions state to `REJECTED` with `0` notes written.

## Where It Fails & Anti-Patterns

1. **Boolean `approved = True` Without `draft_version`:** Lets an analyst edit a draft *after* a reviewer read it and commit unreviewed text to the CRM.
2. **No Expiration Window:** An approval token sitting in an inbox for 2 weeks could commit a note after `POL-DEMO` has already changed versions.

## Hands-On Exercise

Read [`../deliverables/approval-policy.md`](../deliverables/approval-policy.md) and run `python3 -m unittest discover -s modules/05-agentic-workflows/tests -p "test_*.py" -v`.
