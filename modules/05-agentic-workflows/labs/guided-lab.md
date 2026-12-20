# Guided Lab: Replaying Approved, Rejected, Expired, Revised & Restarted Runs

## Commands
```bash
python3 -m unittest discover -s modules/05-agentic-workflows/tests -p "test_*.py" -v
```

## Steps
1. Trace `CASE-0042` through `run_triage()` → `AWAIT_APPROVAL` (`written_notes == []`).
2. Submit a valid `ApprovalDecision` (`APPR-001`) and verify `notes_written_total == 1`; replay `APPR-001` and verify `idempotent_replay == True` and `notes_written_total == 1`.
3. Verify rejected, expired, and post-revision (`draft_version` mismatch) approvals all return `executed == False` and `notes_written_total == 0`.
4. Verify checkpoint reload across two separate `DisputeAgentWorkflow` instances and cross-customer `PermissionError` isolation.

## Pass Criteria
- All 5 tests pass; `deliverables/sample-traces.jsonl` contains zero raw emails or PANs.
