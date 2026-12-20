# Human Approval Policy

1. Only authorized reviewer IDs (`REV-SENIOR-01`, `REV-LEAD-02`) may approve or reject drafts.
2. Every approval record binds `(approval_id, reviewer_id, case_id, draft_version, expires_at)`.
3. Any modification to the draft increments `draft_version` and automatically invalidates prior approvals.
4. Replaying an already-applied `approval_id` is a safe no-op returning the original `note_id`.
5. Missing, rejected, expired, or unauthorized approvals fail closed and execute **zero** CRM writes.
