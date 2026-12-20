# L04 — Access Control, Tenant Isolation & Redaction

## Client Decision

An analyst from Retail Cards (Branch A) accidentally enters a `case_id` belonging to a Wealth Management customer (`CUST-VIP-99`) or attempts to approve their own drafted note. What must the system do?

## Four Mandatory Enforcement Rules

1. **Role-Based Access Control (RBAC):** Separate `analyst` (can run triage/draft) from `senior_reviewer` (can approve/reject) and `platform_admin` (can deploy/rollback).
2. **Separation of Duties (SoD):** The analyst who initiated or edited a draft cannot be the same `actor_id` who approves writing the CRM note.
3. **Tenant / Customer Isolation:** Every state lookup verifies `(requester_tenant, customer_id)` ownership before returning a case record (`PermissionError` on mismatch).
4. **Deterministic PII Redaction:** Run regex/pattern scrubbing on both inbound free-text and outbound logs so emails, PANs, and phone numbers never persist in telemetry.

## Worked Example — Separation of Duties Check

- Request: `actor_id = "ANALYST-01"`, `draft_author_id = "ANALYST-01"`, `action = "approve_note"`.
- Enforcement result: `allowed = False`, `reason = "separation_of_duties_violation"`.
- Audit log records the denied attempt with `X-Correlation-Id` and zero raw PII.

## Exercise

Trace `enforce_access_and_approval()` in [`../src/security_controls.py`](../src/security_controls.py) and verify all three denial paths (unauthorized role, cross-tenant mismatch, self-approval).
