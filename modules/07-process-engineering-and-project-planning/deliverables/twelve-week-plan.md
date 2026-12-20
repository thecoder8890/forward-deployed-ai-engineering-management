# Simulated 12-Week Client Delivery Plan — Meridian Retail Bank

> **Note:** This is the simulated *client engagement schedule* for Meridian Retail Bank, separate from the learner's 6-month self-study plan in `STUDY-PLAN.md`.

## Milestone & Stage-Gate Roadmap

| Sprint | Weeks | Primary Focus | Deliverable Artifacts | Hard Exit Gate |
| :---: | :---: | :--- | :--- | :--- |
| 1 | W1–W2 | Discovery, Architecture & Data Ingestion | M01 Charter, M02 ADR-001, M03 Pipeline | **Gate 1:** Sponsor & Risk approve scope, metrics, and PII redaction |
| 2 | W3–W4 | Grounded RAG & 24-Case Evaluation | M04 RAG Prototype & Benchmark (`94.44%` citation, `100%` abstention) | **Gate 2:** Eval exceeds 90% citation & 0 forbidden violations |
| 3 | W5–W6 | HITL Approval Workflow & SME Audit | M05 State Machine, Idempotent Writes, SME Sign-Off | **Gate 3:** Zero unapproved CRM writes; tenant isolation verified |
| 4 | W7–W8 | Production Hardening & Security Review | M06 Rollback Rehearsal, M09 Security & Governance Pack | **Gate 4:** Rollback PASSED; InfoSec conditional approval |
| 5 | W9–W10 | Assisted Pilot (20 Analysts) | Daily telemetry, adoption tracking, friction log | **Gate 5:** ≥ 4.0 net min saved on adopted cases; 0 SEV-1 incidents |
| 6 | W11–W12 | Operational Handoff & Scale Decision | Reverse-shadowing drills, M08 ROI Readout, M10 Executive Pitch | **Gate 6:** Client Ops & Platform sign `handoff.md` |

## Top External Dependencies

1. **Week 1:** Read-only sandbox access to redacted card-dispute fixtures and active policy PDFs (Owner: Client Data Steward).
2. **Week 5:** Compliance SME allocation increased from 20% to 25% for 24-case evaluation audit (Owner: Head of Compliance).
3. **Week 8:** CAB (Change Advisory Board) review slot pre-booked in Week 4 to avoid pilot delay (Owner: Client Platform Eng).
