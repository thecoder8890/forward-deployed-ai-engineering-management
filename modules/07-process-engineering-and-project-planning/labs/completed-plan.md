# Completed Example Plan — Meridian Retail Bank Card-Dispute Pilot

## 1. Engagement Scope & Non-Goals
- **In Scope:** Card-dispute advisory drafts (`POL-DEMO` v2, `POL-TIMELINE` v1), missing-evidence checklists, mandatory human reviewer approval (`CASE-0042` / `CASE-0043`).
- **Out of Scope:** Automated provisional credit issuance, wire-transfer fraud (`CR-01` deferred to Phase 2), customer-facing chat.

## 2. Stage-Gate Milestones (12 Weeks)
| Sprint | Weeks | Deliverables | Hard Exit Gate | Owner |
| :---: | :---: | :--- | :--- | :--- |
| 1 | W1–W2 | Charter, ADR-001, M03 Pipeline | Sponsor + Risk sign-off; 0 PII leaks | FDE Lead |
| 2 | W3–W4 | M04 RAG + 24-case benchmark | ≥ 90% citation correctness; 100% abstention | FDE ML Eng |
| 3 | W5–W6 | M05 HITL approval + SME audit | Zero unapproved writes; tenant isolation verified | FDE Lead + SME |
| 4 | W7–W8 | M06 Rollback + M09 Security pack | Rollback PASSED; InfoSec conditional approval | Platform + InfoSec |
| 5 | W9–W10 | 20-analyst assisted pilot | ≥ 4.0 net min saved on adopted cases; 0 SEV-1 | Dispute Ops |
| 6 | W11–W12 | Reverse-shadowing + ROI readout | Client independently runs policy refresh & rollback | Client Platform |

## 3. Top 3 Bottlenecks & Mitigations
1. **Compliance SME bandwidth (93.3% in Sprint 3):** Pre-label 12 cases in Sprint 2 and increase SME allocation from 20% to 25% in Sprint 3.
2. **CAB review lead time:** Book Week 8 CAB slot in Week 4 with draft `release-manifest.json`.
3. **Mid-pilot scope creep (`CR-01`):** Route through formal Change Request with Option A (defer to Phase 2) recommended.

## 4. Handoff Exit Criteria
- Client engineers lead policy refresh, rollback rehearsal, and reviewer revocation drills in Week 11 with zero FDE intervention.
