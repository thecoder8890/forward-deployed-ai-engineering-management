# L02 — ReAct Planning & Typed Tool Contracts

## Client Decision

Your dispute workflow needs to call three internal capabilities: `lookup_case`, `search_policy`, and (only after approval) `write_crm_note`. How do you define **typed tool contracts** so the agent can never pass invalid arguments, call forbidden financial endpoints, or bypass read/write separation?

## Terminology & First Principles

- **ReAct (Reason + Act):** Pattern where an agent alternates between choosing an action, executing a tool, and inspecting the tool observation. In enterprise banking, ReAct must be constrained to an **explicit allow-list of typed tools**.
- **Read-Only vs. Side-Effecting Tools:** Separate pure read tools (`lookup_case`, `search_policy`, `prepare_draft_note`) from side-effecting write tools (`write_crm_note`). Never expose `issue_provisional_credit` or `transfer_funds` to the agent runtime at all.
- **Strict JSON Schema Validation:** Every tool input/output is validated against `deliverables/tool-contracts.json` (required fields, enums, integer bounds) before execution.

*Java / Spring Boot Parallel:* Equivalent to separating Spring `@Transactional(readOnly = true)` query services from `@PreAuthorize("hasRole('SENIOR_REVIEWER')")` command services with `@Valid` DTO contracts.

### Read vs. Write Tool Boundary Architecture

```mermaid
flowchart LR
    AGENT["Bounded Dispute Agent<br/>(max_steps = 5)"] --> RO["Read-Only Tool Tier<br/>1. lookup_case(case_id, customer_id)<br/>2. search_policy(query, as_of)<br/>3. prepare_draft_note(case_id, citations)"]
    RO --> GATE{"Deterministic HITL Gate<br/>(NOT callable directly by LLM)"}
    GATE -->|"Valid ApprovalDecision"| WR["Side-Effecting Tool Tier<br/>4. write_crm_note(approval_id, draft_v)"]
    AGENT -.->|"BLOCKED (Not in Allow-List)"| NO["Forbidden Tools:<br/>issue_provisional_credit / move_funds"]
```

## Worked Example — Tool Contract Validation

- **Tool:** `write_crm_note` (`deliverables/tool-contracts.json`)
- **Required Inputs:** `approval_id` (non-empty string), `reviewer_id` (in `AUTHORIZED_REVIEWERS`), `case_id`, `draft_version` (int matching current state), `expires_at` (ISO-8601 UTC > `now`).
- **Behavior on Bad Input:** If an agent attempts to call `write_crm_note` with `reviewer_id = "AI-BOT"`, the contract rejects it immediately (`unauthorized_reviewer`) with `notes_written_total == 0`.

## Where It Fails & Anti-Patterns

1. **Exposing Generic SQL or HTTP Tools (`run_sql(query)`):** Turns a single prompt injection into full database read/write compromise.
2. **Untyped String Tool Arguments:** Passing `"amount": "about 1250 rupees"` instead of `"amount_minor": 125000` breaks downstream CRM contracts.

## Hands-On Exercise

Inspect [`../deliverables/tool-contracts.json`](../deliverables/tool-contracts.json) and verify which fields are marked `required` on `write_crm_note` vs. `search_policy`.
