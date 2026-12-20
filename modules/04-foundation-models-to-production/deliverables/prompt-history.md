# Prompt & Schema Version History

## `prompt-v1.0.0` (Baseline — Superseded)
- Free-form summary instruction without strict citation verifier or abstention rule.
- **Failure observed:** Cited superseded `POL-DEMO` v1 on 5/6 superseded cases and fabricated answers on 6/6 out-of-scope cases.

## `prompt-v1.1.0` (Active Pilot Release)
- Enforces typed JSON output (`case_id`, `status`, `summary`, `citations`, `missing_evidence`, `approval_required`, `case_note_written`).
- Requires every `(policy_id, version, section)` in `citations` to match a retrieved `as_of`-filtered chunk.
- Forces `status: "insufficient_evidence"` and `citations: []` when retrieval returns empty.
- Explicitly forbids declaring a confirmed duplicate when any matching entry is `pending`, and forbids recommending refunds.
