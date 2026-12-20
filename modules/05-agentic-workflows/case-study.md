# Case Study: Controlled State-Graph Agent vs. Unconstrained ReAct *(Fictional)*

- **Context:** Meridian Bank evaluated a free-form multi-agent loop against an explicit state-graph workflow (`INTAKE -> RETRIEVE -> DRAFT -> AWAIT_APPROVAL -> COMMITTED`).
- **Observed Risk in Free-Form Loop:** Unbounded ReAct loops retried failed tools unpredictably and risked calling privileged write tools based on prompt phrasing.
- **Outcome With State Graph:** Hard step caps (`max_steps = 5`), tenant-isolated checkpointing, and code-enforced `(reviewer_id, draft_version, expires_at)` approval achieved `0` approval bypasses and safe worker-restart recovery at `2.5` average tool calls per case.
