# L06: Drift and Ongoing Quality

**Client decision:** Two months after launch, Meridian's weekly audit shows unsupported recommendations rose from 1.5% to 6.0%. You must diagnose whether the cause is **input mix shift** (new UPI/crypto queries), a **stale policy index**, or **model/prompt regression**—and execute a clean rollback.

## Prerequisites & Glossary
- Completed [L05](./05-evaluation-metrics.md).

## Distinguishing Three Types of Production Drift

| Drift Type | Symptom | Fast Diagnostic Check | Corrective Action |
|---|---|---|---|
| **Input Mix Shift** | Abstention rate spikes; new merchant/rail terms appear (e.g., BNPL, UPI) | Compare query-category distribution vs. baseline | Expand scope or add clear out-of-scope UX banner |
| **Stale Policy Index** | Analysts flag outdated rule citations right after Compliance edits a policy | Compare `lineage.csv` `content_sha256` & `effective_from` vs. Policy Repo | Trigger immediate ETL re-index + freshness alert (<60m) |
| **Model / Prompt Regression** | Held-out 24-case benchmark score drops on unchanged policies | Re-run `eval_runner.py` against pinned release manifest | Roll back prompt/model version immediately (`M06`) |

## Alert, Investigation Checklist & Rollback Condition
- **Alert trigger:** Abstention rate shifts >10 pp day-over-day, citation verifier rejects >3% of drafts, or policy index lag exceeds 60 minutes.
- **Rollback trigger:** Any release whose held-out citation correctness drops below 95% or appropriate abstention drops below 90% is rolled back automatically to the prior verified release manifest.

## Independent Exercise
Review [`deliverables/error-analysis.md`](../deliverables/error-analysis.md) and write one concrete alert threshold for Meridian's crypto/UPI out-of-scope traffic spike.
