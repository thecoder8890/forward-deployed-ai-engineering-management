# Controlled Agent State Graph

```mermaid
stateDiagram-v2
  [*] --> INTAKE
  INTAKE --> RETRIEVE: lookup_case OK
  RETRIEVE --> ABSTAIN: No active policy (CASE-0043)
  RETRIEVE --> AWAIT_APPROVAL: Draft v1 grounded (CASE-0042)
  AWAIT_APPROVAL --> AWAIT_APPROVAL: revise_draft (v1 -> v2, invalidates old approval)
  AWAIT_APPROVAL --> COMMITTED: Valid approval (1 idempotent write)
  AWAIT_APPROVAL --> REJECTED: Reviewer rejects (0 writes)
  AWAIT_APPROVAL --> EXPIRED: Approval TTL elapsed (0 writes)
  COMMITTED --> COMMITTED: Replay same approval_id (0 extra writes)
```

*Text description:* Cases enter at `INTAKE`, retrieve active policy, and either `ABSTAIN` (`CASE-0043`) or pause at `AWAIT_APPROVAL` (`CASE-0042`). Edits increment `draft_version` and invalidate old approvals; only a valid unexpired approval transitions to `COMMITTED` with exactly one idempotent write.
