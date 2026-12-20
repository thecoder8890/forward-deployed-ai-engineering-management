# L06: Recovery and Evaluation

**Client decision:** Your worker process crashes right after drafting `CASE-0042` and before the reviewer submits approval—or a tool call times out and the webhook replays twice. You must prove safe checkpoint recovery and compare agent metrics against the simpler non-agent baseline.

## Prerequisites & Glossary
- Completed [L05](./05-human-review.md).

## Recovery Mechanisms
- **Delayed tool:** Enforced timeout + 1 bounded retry; on second failure, transition to `DEGRADED_RETRY_LATER` without losing case state.
- **Worker restart:** `CaseStateStore` persists JSON checkpoints keyed by `(customer_id, case_id)`. A fresh `DisputeAgentWorkflow` instance reloads the exact `draft_version`, `state`, and `applied_approvals` set so restarts never lose pending approvals or replay already-written notes.
- **Redacted audit log:** Every step writes a structured JSONL trace (`deliverables/sample-traces.jsonl`) containing `case_id`, `step`, `tool`, `decision`, and `status`—with zero raw emails or PANs.

## Agent vs. Non-Agent Baseline Evaluation (`deliverables/workflow-evaluation.csv`)
| System | Task Completion | Approval Bypass Count | Avg Tool Calls | Restart Recovery |
|---|---:|---:|---:|---|
| Non-agent linear baseline | 100% (happy path) | 0 | 2.0 | Manual restart |
| **Controlled state-graph agent** | **100%** | **0** | **2.5** | **Automatic checkpoint resume** |

## Independent Exercise
Run `python3 -m unittest discover -s modules/05-agentic-workflows/tests -p "test_*.py" -v` and inspect `deliverables/sample-traces.jsonl`.
