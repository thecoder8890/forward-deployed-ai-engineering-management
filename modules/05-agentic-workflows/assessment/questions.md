# Module 05 Assessment (40 Points)

- **Part A — Multiple Choice:** 8 questions × 1 pt = **8 points**
- **Part B — Scenario Analysis:** 3 questions × 4 pts = **12 points**
- **Part C — Practical Task:** 1 deliverable = **20 points**

## Part A: Multiple Choice (8 Points)
1. **Q1 (1 pt):** Why should human approval enforcement live in deterministic application code rather than the system prompt?
   - A) Prompts are too short.
   - B) Prompt instructions are probabilistic and bypassable; application-layer state machines guarantee fail-closed authorization.
   - C) Python cannot read prompts.
   - D) Reviewers cannot read JSON.
2. **Q2 (1 pt):** What happens when an analyst edits a draft (`draft_version` 1 → 2) after a reviewer already approved version 1?
   - A) The old approval automatically applies to version 2.
   - B) The old approval fails with `stale_draft_version` and writes 0 CRM notes until version 2 is approved.
   - C) The CRM deletes the case.
   - D) The edit is silently ignored.
3. **Q3 (1 pt):** Which orchestration framework is best aligned with explicit state transitions, durable checkpoints, and interrupt-before-write HITL?
   - A) Raw bash scripts
   - B) LangGraph (explicit directed state graph with checkpointers)
   - C) Unbounded conversational multi-agent debate
   - D) Static HTML
4. **Q4 (1 pt):** What must happen when the exact same `approval_id` is submitted twice due to a network retry?
   - A) Write two identical CRM notes.
   - B) Return the original `note_id` idempotently with 0 additional writes.
   - C) Crash the worker.
   - D) Delete the first note.
5. **Q5 (1 pt):** How should `CaseStateStore` prevent `CUST-BETA-02` from reading `CUST-ALPHA-01`'s retained `CASE-0042` state?
   - A) Store all cases in one shared global list.
   - B) Require matching `(customer_id, case_id)` on every read/write and raise `PermissionError` on mismatch.
   - C) Rely on LLM politeness.
   - D) Clear memory only once a month.
6. **Q6 (1 pt):** Which error from `lookup_case` should NOT be retried?
   - A) `503 Service Unavailable`
   - B) Network read timeout
   - C) `404 Case Not Found` (terminal error)
   - D) Temporary DNS blip
7. **Q7 (1 pt):** What allows a worker process to resume safely after crashing while a case sits in `AWAIT_APPROVAL`?
   - A) Re-running from scratch and ignoring prior approvals.
   - B) Persisting durable checkpoints (`state`, `draft_version`, `applied_approvals`) keyed by `case_id`.
   - C) Increasing `max_steps` to 100.
   - D) Disabling logging.
8. **Q8 (1 pt):** When is a simpler non-agent linear pipeline preferable to a tool-selecting agent?
   - A) When every request follows the exact same fixed sequence and dynamic tool selection adds latency/risk without value.
   - B) Never—agents are always better.
   - C) Only when there are no unit tests.
   - D) Only for images.

## Part B: Scenario Questions (12 Points)
- **S1 (4 pts):** A reviewer approves Draft v1 at `10:00` while another analyst edits the case at `10:01`. Walk through how `draft_version` and `case_version` prevent a stale write.
- **S2 (4 pts):** A network blip causes the UI to POST `APPR-001` three times in 2 seconds. Explain how your workflow guarantees `notes_written_total == 1`.
- **S3 (4 pts):** Compare LangGraph vs. AutoGen for Meridian Bank's regulated dispute workflow and explain why you rejected AutoGen for Phase 1.

## Part C: Practical Task (20 Points)
Run `modules/05-agentic-workflows/tests/test_agent_workflow.py` and verify all 5 acceptance invariants (valid approval = 1 write, replay = 0 extra writes, reject/expire/stale = 0 writes, cross-customer isolation, and checkpoint restart recovery).
