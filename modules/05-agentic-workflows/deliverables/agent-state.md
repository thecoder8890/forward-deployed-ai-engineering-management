# Agent State & Memory Specification

## Scopes
1. **Request Context (Ephemeral):** `correlation_id`, `analyst_id`, request timer — discarded after response.
2. **Durable Case State (Keyed by `(customer_id, case_id)`):** `state`, `draft_version`, `draft`, `written_notes`, `applied_approvals`, `traces`. Persisted to checkpoint store for restart safety.
3. **Retention & Deletion:** Analyst scratch prompts expire after 30 days; redacted regulatory approval audit records (`approval_id`, `reviewer_id`, `draft_version`, `note_id`) are retained per bank audit policy (5 years, illustrative) without raw PII.
