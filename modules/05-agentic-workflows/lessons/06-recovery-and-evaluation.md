# L06 — Crash Recovery, Restart Safety & Agent Evaluation

## Client Decision

Meridian's container orchestrator restarts the worker pod while `CASE-0042` is sitting in `AWAIT_APPROVAL` waiting for `REV-SENIOR-01`. When the new pod boots and receives the approval webhook, how do you guarantee **zero lost state, zero duplicate notes, and auditable traces**?

## Terminology & First Principles

- **Checkpoint Persistence (`CaseStateStore`):** After every state transition (`INTAKE → AWAIT_APPROVAL → COMMITTED`), persist the full `CaseRecord` (including `draft_version`, `applied_approvals`, and `traces`) to durable storage (`checkpoint_path` locally; PostgreSQL in production).
- **Restart Recovery Test:** Instantiate a brand-new `CaseStateStore(checkpoint_path)` and `DisputeAgentWorkflow` object (simulating a cold pod restart), submit the pending approval, and verify it commits cleanly once—and that a replay still stays idempotent!
- **Agent Evaluation Beyond Accuracy:** Measure **step count**, **tool-call validity**, **unapproved-write count (must be 0)**, **recovery success**, and **trace completeness** (`deliverables/sample-traces.jsonl`).

### Cold-Restart Checkpoint Recovery Sequence

```mermaid
sequenceDiagram
    autonumber
    participant UI as Analyst / Reviewer UI
    participant W1 as Worker Pod #1
    participant DB as Durable Checkpoint Store
    participant W2 as Worker Pod #2 (After Restart)

    UI->>W1: run_triage(CASE-0042)
    W1->>DB: Save Checkpoint (state=AWAIT_APPROVAL, draft_v=1)
    W1-->>UI: Draft Ready (approval_required=true)
    Note over W1: Pod #1 Crashes / Restarts!
    UI->>W2: submit_approval(APR-42, draft_v=1)
    W2->>DB: Load Checkpoint (CASE-0042, CUST-1001)
    DB-->>W2: state=AWAIT_APPROVAL, draft_v=1
    W2->>DB: Commit 1 Note + Save applied_approvals[APR-42]
    W2-->>UI: 200 OK (executed=true, notes_written_total=1)
```

## Worked Example — Verified `test_worker_restart_recovers_checkpoint_safely`

1. Worker 1 runs `run_triage(case_42)` using a temporary JSON checkpoint file and exits.
2. Worker 2 boots fresh from the same checkpoint file, loads `CASE-0042` (`state == "AWAIT_APPROVAL"`), commits `APR-42`, and writes `1` note.
3. Worker 3 boots fresh from the same checkpoint file and replays `APR-42` → returns `idempotent_replay: true`, `notes_written_total == 1`.

## Where It Fails & Anti-Patterns

1. **Checkpointing Only at End of Workflow:** Losing state during `AWAIT_APPROVAL` forces analysts to re-triage cases after every deployment rollout.
2. **Evaluating Only Final Text Quality:** Ignoring step count, duplicate writes, and trace completeness hides dangerous workflow bugs until production.

## Hands-On Exercise

Inspect [`../deliverables/sample-traces.jsonl`](../deliverables/sample-traces.jsonl) and [`../deliverables/workflow-evaluation.csv`](../deliverables/workflow-evaluation.csv) to verify every state transition is logged cleanly.
