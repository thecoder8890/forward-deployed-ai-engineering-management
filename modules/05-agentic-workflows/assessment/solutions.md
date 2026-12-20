# Module 05 Assessment Solutions, Rubric & Remediation Map

## Part A: Multiple Choice Answers (8 Points)
1. **B** — Authorization must be deterministic and fail-closed in application code.
2. **B** — Version mismatch invalidates prior approval (`stale_draft_version`).
3. **B** — LangGraph models explicit state graphs, checkpoints, and interrupts natively.
4. **B** — Idempotency on `approval_id` prevents duplicate writes.
5. **B** — Tenant/customer scoping on every store access enforces hard isolation.
6. **C** — `404` is terminal; retrying wastes budget and latency.
7. **B** — Durable checkpoints let fresh workers resume exact state and applied approvals.
8. **A** — Fixed workflows are cheaper, faster, and more predictable when branching isn't needed.

## Part B: Scenario Model Answers (12 Points)
- **S1 (4 pts):** Editing increments `draft_version` (`1 → 2`) in `CaseStateStore` and `case_version` in CRM. Submitting an approval bound to `draft_version = 1` fails locally with `stale_draft_version` (and would return `409 Conflict` at CRM), writing 0 notes until v2 is reviewed.
- **S2 (4 pts):** `applied_approvals` maps `APPR-001 -> NOTE-CASE-0042-v1-1` inside the persisted checkpoint (and `X-Idempotency-Key` enforces the same at CRM). Calls 2 and 3 return `idempotent_replay: True` with the original `note_id` and `notes_written_total == 1`.
- **S3 (4 pts):** LangGraph enforces deterministic graph transitions and interrupt-before-write checkpoints; AutoGen's open-ended multi-agent conversation pattern is harder to bound, audit, and guarantee zero unauthorized tool calls under banking compliance.

## Part C: Practical Task Rubric (20 Points)
- **Approval & Idempotency (8 pts):** Valid approval = 1 write; replay = 0 extra writes; reject/expire/stale = 0 writes.
- **State Isolation (4 pts):** Cross-customer access raises `PermissionError`.
- **Restart Recovery (4 pts):** Checkpoint reload preserves state across worker instances.
- **Audit Traces & Baseline Comparison (4 pts):** Redacted `sample-traces.jsonl` and `workflow-evaluation.csv` verified.

## Remediation Map
- Q1, Q2, Q4, S1, S2 → [L05](../lessons/05-human-review.md)
- Q3, Q8, S3 → [L01](../lessons/01-workflow-or-agent.md), [L04](../lessons/04-orchestration-frameworks.md)
- Q5 → [L03](../lessons/03-state-and-memory.md)
- Q6, Q7 → [L02](../lessons/02-planning-and-tools.md), [L06](../lessons/06-recovery-and-evaluation.md)
