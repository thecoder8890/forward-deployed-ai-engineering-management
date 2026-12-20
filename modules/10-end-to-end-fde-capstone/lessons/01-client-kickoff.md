# L01 — Client Kickoff & Evidence Assembly

## Client Decision

At the end of Week 12, Meridian Retail Bank's Executive Steering Committee (CFO, CRO, Head of Cards, Head of Platform Engineering) convenes for a 30-minute Go/No-Go decision on moving from the 20-analyst pilot to broader retail rollout.

## Stitching Modules 01–09 into One Coherent Narrative

A capstone fails when it feels like nine disconnected homework files. Forward Deployed Engineers organize all prior artifacts around **one stable case ID (`CASE-0042`)** and one negative control (`CASE-0043`):

| Evidence Pillar | Source Modules | Anchor Proof Point |
| :--- | :--- | :--- |
| Problem & Baseline | M01, M07 | `18.42 min` mean active touch (`m01_tickets.csv`); `4.0 net min` conservative target |
| Architecture & Data | M02, M03 | ADR-001 RAG choice; `30 = 24 + 3 + 3` reconciliation; zero raw emails |
| Accuracy & Safety | M04, M05, M09 | `94.44%` citation correctness, `100%` abstention, idempotent HITL approval, prompt-injection quarantine |
| Production & Economics | M06, M08 | Automated rollback rehearsal `PASSED`; Month-10 steady-state / Month-12 ramp-up payback (`28.57%` / `21.43%` ROI) |

## Exercise

Open [`../deliverables/evidence-index.md`](../deliverables/evidence-index.md) and confirm every single claim in `executive-summary.md` traces to a runnable script or CSV file in this repository.
