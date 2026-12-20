# L03: State and Memory

**Client decision:** During load testing, a shared global `memory = []` list accidentally leaks `CUST-ALPHA-01`'s `CASE-0042` transaction summary into `CUST-BETA-02`'s `CASE-0043` prompt. You must enforce strict state separation and cross-case isolation.

## Prerequisites & Glossary
- Completed [L02](./02-planning-and-tools.md).

## Three Distinct Memory Scopes (Java ThreadLocal / DB Entity Analogy)
1. **Request Context (Ephemeral):** Correlation ID, authenticated analyst ID, single-request latency timer. Discarded when HTTP request finishes.
2. **Durable Case State (Keyed by `(tenant/customer_id, case_id)`):** Draft versions, approval records, written note IDs, and checkpointed workflow step. Persisted to database/store so restarts resume cleanly.
3. **Conversation / Session History (Optional, Scoped Strictly to `case_id`):** Never shared across different `customer_id` or `case_id` boundaries; subject to explicit retention/deletion policy (e.g., 30-day TTL).

## Worked Isolation Verification (`src/agent_workflow.py`)
Every state read/write in `CaseStateStore` requires both `customer_id` and `case_id`:
- Attempting to read `CASE-0042` (`CUST-ALPHA-01`) with credentials for `CUST-BETA-02` raises `PermissionError("Cross-customer state access denied")`.
- Tested automatically in `tests/test_agent_workflow.py::test_cross_customer_state_isolation`.

## Independent Exercise
Review [`deliverables/agent-state.md`](../deliverables/agent-state.md) and explain why deleting a customer's conversation history must *not* delete the redacted regulatory approval audit log.
