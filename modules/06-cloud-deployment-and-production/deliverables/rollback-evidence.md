# Rollback Rehearsal Evidence

- **Executed at (UTC):** `2026-12-20T19:03:58Z`
- **Rehearsal command:** `python3 modules/06-cloud-deployment-and-production/src/rollback_rehearsal.py`
- **Overall result:** `PASSED`
- **Automatic rollback triggered on Release B failure:** `True`

## Observed Stage-by-Stage Results (`CASE-0042`)

| Stage | Release ID | `/healthz` | `/readyz` | Ready Reason | `POST /v1/disputes/analyze` | Case Status / Error | Citations | Elapsed (ms) |
| :--- | :--- | :---: | :---: | :--- | :---: | :--- | :--- | ---: |
| 1. Baseline (Release A) | `rel-2026-03-15-a` | 200 | 200 | `ok` | 200 | `needs_review` | POL-DEMO v2 §4.2 | 0.159 |
| 2. Faulty Rollout (Release B) | `rel-2026-03-16-b-faulty` | 200 | 503 | `empty_policy_index` | 503 | `SERVICE_NOT_READY` | none | 0.013 |
| 3. Restored (Release A) | `rel-2026-03-15-a` | 200 | 200 | `ok` | 200 | `needs_review` | POL-DEMO v2 §4.2 | 0.075 |

## Verification Notes & Local Scope Boundaries

- **Verified locally (in-process HTTP router):** Release A readiness and `CASE-0042` citation fidelity, fail-closed `503 SERVICE_NOT_READY` on faulty Release B (broken policy index checksum), and full behavioral restoration after rolling back to Release A's bundled manifest and policy index.
- **Not tested locally (requires Docker / socket bind / cloud account):** Live TCP socket binding in restricted sandboxes, container image build (`docker build`), cloud load balancer drain timing, and live Terraform `apply` against AWS/Azure/GCP.
