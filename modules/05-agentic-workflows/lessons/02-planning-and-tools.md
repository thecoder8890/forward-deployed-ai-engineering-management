# L02: Planning and Tool Use

**Client decision:** Your dispute assistant needs three capabilities: look up a case, search active policies, and prepare a proposed note. You must define typed tool contracts so malformed inputs or transient timeouts fail safely without corrupting state.

## Prerequisites & Glossary
- Completed [L01](./01-workflow-or-agent.md).

## ReAct With Typed Tool Boundaries
In **ReAct (Reason + Act)**, each step records `(Thought / Decision, Tool Name, Validated Input, Observation)`. In enterprise systems—just like typed Spring Boot service interfaces—every tool enforces a strict JSON schema:
1. `lookup_case(case_id: str)` → read-only; returns redacted case + transactions; raises `TerminalNotFoundError` if absent or `TransientTimeoutError` (retryable up to 1 time).
2. `search_policy(question: str, as_of: str)` → read-only; returns date-filtered grounded chunks.
3. `prepare_draft_note(case_id: str, draft_version: int, summary: str, citations: list)` → creates a pending draft record (`case_note_written: false`); **cannot write to CRM**.
4. `write_crm_note(case_id: str, draft_version: int, approval_record: dict)` → **privileged tool**; strictly rejects execution unless `approval_record` is valid, unexpired, matches `draft_version`, and has not been replayed.

See [`deliverables/tool-contracts.json`](../deliverables/tool-contracts.json) for full schemas and retry rules.

## Independent Exercise
Why must `lookup_case` distinguish a **terminal error** (`404 Case Not Found`) from a **transient error** (`503 CRM Timeout`)? Check [assessment/solutions.md](../assessment/solutions.md).
