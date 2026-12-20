# Independent Challenge: Adding a Timeout Retry Policy & Second Approver

## Task
1. Extend a copy of `DisputeAgentWorkflow` to require **two distinct reviewers** (`REV-SENIOR-01` AND `REV-LEAD-02`) whenever any transaction in a case exceeds `amount_minor >= 500000` (INR 5,000.00).
2. Write unit tests verifying that a single approval pauses in `AWAIT_SECOND_APPROVAL` with `0` CRM writes, and only the second distinct reviewer commits the note.
3. Verify that the same reviewer submitting two approvals with different `approval_id`s is rejected (`duplicate_reviewer_not_allowed`).

## Pass Criteria
- Dual-approval enforcement happens strictly in Python code, never in prompt text.
- All existing isolation and replay invariants continue to pass.
