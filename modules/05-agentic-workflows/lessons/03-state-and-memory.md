# L03 — State Management, Memory & Cross-Customer Isolation

## Client Decision

Two analysts triage `CASE-0042` (`CUST-1001`) and `CASE-0099` (`CUST-2002`) simultaneously on the same service instance. How do you manage **short-term workflow state** and **persistent checkpoints** so customer data can never bleed across sessions or cases?

## Terminology & First Principles

- **Workflow State (`CaseRecord`):** Explicit, typed record storing `case_id`, `customer_id`, `state`, `draft_version`, `draft`, `written_notes`, `applied_approvals`, and `traces`.
- **Cross-Customer Isolation:** Every read and write in `CaseStateStore.get(case_id, customer_id)` enforces exact `rec.customer_id == customer_id` ownership and raises `PermissionError` on mismatch.
- **No Shared Conversational Memory Across Customers:** Never store customer dispute facts in a shared global vector memory or static module-level list.

*Java / Spring Boot Parallel:* Storing per-request state in a Spring `@Singleton` field causes catastrophic thread-safety and cross-user data leaks; always scope state strictly to the `(tenant_id, customer_id, case_id)` primary key in a durable store (PostgreSQL/Redis).

### Tenant-Isolated State Store & Checkpoint Architecture

```mermaid
flowchart TB
    REQ1["Analyst A Request<br/>(case_id=CASE-0042, customer_id=CUST-1001)"] --> STORE["CaseStateStore<br/>(Durable JSON / DB Checkpoint)"]
    REQ2["Analyst B Request<br/>(case_id=CASE-0042, customer_id=CUST-9999)"] --> STORE
    STORE --> CHK{"rec.customer_id ==<br/>requester.customer_id?"}
    CHK -->|"Yes (CUST-1001)"| OK["Return CaseRecord<br/>(state, draft_version, traces)"]
    CHK -->|"No (CUST-9999)"| DENY["Raise PermissionError<br/>(403 TENANT_ISOLATION_VIOLATION)"]
```

## Worked Example — Cross-Customer Isolation Test (`tests/test_agent_workflow.py`)

1. `wf.run_triage(case_42)` persists `CASE-0042` owned by `CUST-1001`.
2. A second caller attempts `wf.submit_approval(apr, customer_id="CUST-OTHER")`.
3. `CaseStateStore.get()` immediately raises `PermissionError("Cross-customer state access denied...")` before any approval logic executes.
4. `written_notes` remains empty (`0` notes written).

## Where It Fails & Anti-Patterns

1. **Keying State Only by `case_id`:** Allows IDOR (Insecure Direct Object Reference) if an analyst guesses or mistypes another customer's case ID.
2. **Keeping State Only in RAM:** A container restart during a 2-hour human review window wipes out `draft_version` and `applied_approvals`, breaking idempotency!

## Hands-On Exercise

Inspect [`../deliverables/agent-state.md`](../deliverables/agent-state.md) and run `test_cross_customer_state_isolation` in `tests/test_agent_workflow.py`.
