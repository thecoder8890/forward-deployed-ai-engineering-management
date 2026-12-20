# L05: Human Review

**Client decision:** A senior reviewer approves Draft v1 of `CASE-0042` at `10:00`, but before the note posts, an analyst edits the draft to Draft v2 (adding an unverified refund promise). What happens if the system executes the old approval? You must bind every approval cryptographically/structurally to `(reviewer_id, case_id, draft_version, expires_at)`.

## Prerequisites & Glossary
- Completed [L04](./04-orchestration-frameworks.md).

## Five Human-Review Paths (All Enforced in `src/agent_workflow.py`)
1. **Approve (Valid):** `decision == "approve"`, `reviewer_id` authorized, `draft_version` matches current draft, `now <= expires_at`, and `approval_id` not previously applied → executes **exactly 1** simulated CRM note write.
2. **Reject:** `decision == "reject"` → transitions case to `REJECTED`, writes **0** CRM notes, logs rationale.
3. **Expire (Timeout):** `now > expires_at` → fails closed, writes **0** CRM notes, requires fresh review.
4. **Revise (Stale Approval):** Editing the draft increments `draft_version` (`1 → 2`) and invalidates any prior approval bound to `draft_version = 1` → writes **0** CRM notes until v2 is explicitly approved.
5. **Replay (Duplicate Submit):** Re-submitting an already-executed `approval_id` returns the prior `note_id` idempotently and writes **0** additional notes.

## Review Question
*What happens when a reviewer approves a draft while another person edits the case?*  
**Answer:** The edit increments `draft_version` (and `case_version` in CRM). The approval bound to the old `draft_version` fails validation (`stale_draft_version`) and writes nothing, forcing a fresh review of the updated draft.
