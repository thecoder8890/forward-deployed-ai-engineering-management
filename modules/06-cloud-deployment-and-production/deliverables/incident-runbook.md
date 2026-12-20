# Incident Runbook — Meridian Dispute Assistant

## Severity Definitions

- **SEV-1 (Critical):** Unauthorized CRM note write, cross-customer data leak, or PII exposed in logs. *Action:* Immediately set `SERVICE_MODE=read_only`, revoke write credentials, escalate to Security & Compliance within 15 minutes.
- **SEV-2 (High):** `/readyz` failing (`503`), abstention rate > 50%, or citation correctness drops below 90%. *Action:* Execute atomic release rollback to `rollback_target` in `release-manifest.json`.
- **SEV-3 (Medium):** Elevated p95 latency (> 5s) or transient CRM timeout on `/v1/disputes/approve`. *Action:* Analysts fall back to manual policy lookup; retry idempotent approvals using the same `approval_id`.

## Standard Rollback Procedure (SEV-2)

1. **Confirm symptom:** Check `GET /readyz` and `GET /metrics` with a fresh `X-Correlation-Id`.
2. **Identify last known good bundle:** Read `rollback_target` from `deliverables/release-manifest.json`.
3. **Revert atomically:** Restore the prior release bundle (code image + prompt template + verified `policy_chunks.json`). Never revert code alone if the policy index changed.
4. **Verify canary case:** Send `CASE-0042` to `POST /v1/disputes/analyze` and confirm `status == "needs_review"` with `POL-DEMO` v2 §4.2 cited and `case_note_written == false`.
5. **Document post-incident:** Append root cause, blast radius, and prevention action to the weekly ops review.
