# Module 05 One-Page Revision & Interview Prep

## Key Decisions to Remember
1. **Use the simplest control structure that works:** Prefer explicit state graphs with hard step caps over unbounded ReAct loops.
2. **Enforce approvals in code, never prompts:** Bind `(approval_id, reviewer_id, case_id, draft_version, expires_at)`.
3. **Scope state strictly by `(customer_id, case_id)`:** Zero shared global memory across customers.
4. **Make every write idempotent & checkpointed:** Survive duplicate webhooks and worker restarts cleanly.

## 5 FDE Interview Questions & Concise Answers
1. **Q: Why use a state-graph workflow instead of an autonomous agent for banking disputes?**  
   *A:* Explicit transitions, bounded tool calls, durable pause/resume for human review, and deterministic auditability.
2. **Q: What happens if a draft is edited right after a reviewer clicks Approve?**  
   *A:* The edit bumps `draft_version`; the approval bound to the old version fails closed with `stale_draft_version` and writes nothing.
3. **Q: How do you guarantee a retried approval doesn't write two CRM notes?**  
   *A:* Record `approval_id -> note_id` in durable state and pass `X-Idempotency-Key` to the CRM write endpoint.
4. **Q: How do you test cross-customer memory isolation?**  
   *A:* Run two customers' cases (`CASE-0042`, `CASE-0043`) in the same store and assert that reading one with the other's `customer_id` raises `PermissionError`.
5. **Q: When is a non-agent linear pipeline better than an agent?**  
   *A:* Whenever the steps are fixed and predictable—avoiding extra LLM routing calls, latency, and failure modes.
