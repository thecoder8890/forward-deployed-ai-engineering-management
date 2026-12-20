# Guided Lab — Packaging, Readiness Gating & Rollback Rehearsal

## Goal

Run the Meridian Dispute Assistant HTTP router locally, verify liveness vs. readiness separation, confirm PII redaction in structured logs, and execute an automated Release A → faulty Release B → restored Release A rollback rehearsal.

## Inputs & Prerequisites

- `shared/data/policy_chunks.json` and `shared/data/cases.json`
- `modules/06-cloud-deployment-and-production/deliverables/release-manifest.json`
- Python 3.10+ (stdlib only; no Docker or cloud credentials required)

## Step-by-Step Commands (from Repository Root)

1. **Run the rollback rehearsal:**
   ```bash
   python3 modules/06-cloud-deployment-and-production/src/rollback_rehearsal.py
   ```
2. **Inspect generated evidence:**
   Open `modules/06-cloud-deployment-and-production/deliverables/rollback-evidence.md` and confirm:
   - Stage 1 (Release A): `/healthz = 200`, `/readyz = 200`, `CASE-0042` returns `needs_review` citing `POL-DEMO v2 §4.2`.
   - Stage 2 (Faulty Release B): `/healthz = 200`, `/readyz = 503` (`empty_policy_index`), `POST /v1/disputes/analyze` fails closed with `503 SERVICE_NOT_READY`.
   - Stage 3 (Restored Release A): `/readyz = 200` and `CASE-0042` citations match Stage 1 exactly.
3. **Run the test suite:**
   ```bash
   python3 -m unittest discover -s modules/06-cloud-deployment-and-production/tests -p "test_*.py" -v
   ```

## Failure Cases & Troubleshooting

- **Socket bind permission error in sandboxed CI:** Use `dispatch_http()` in `src/service.py` (Spring `MockMvc` pattern) rather than opening a TCP socket when running inside restricted sandboxes.
- **Unchanged behavior after code-only rollback:** Check `policy_index_version` in `release-manifest.json`. Reverting app code without reverting the policy index leaves stale or broken citations intact.

## Pass Criteria

- All 4 unit tests in `tests/test_service.py` pass.
- `rollback-evidence.md` records `PASSED` with `rollback_triggered: True`.
- No raw email address appears in `runtime.logs`.
