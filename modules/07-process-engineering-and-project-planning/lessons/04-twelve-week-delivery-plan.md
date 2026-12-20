# L04 — Twelve-Week Client Delivery Plan

## Client Decision

The Sponsor asks for a single-page milestone schedule with hard go/no-go gates before any live analyst uses the system.

## Stage-Gate Structure (Simulated 12-Week Client Plan)

| Phase | Weeks | Key Milestones | Hard Exit Gate |
| :--- | :---: | :--- | :--- |
| 1. Discovery & Architecture | W1–W2 | Problem statement, ADR-001, data contract | Sponsor + Risk sign-off on scope & metrics |
| 2. Data & RAG Core | W3–W5 | M03 pipeline, M04 24-case eval benchmark | Citation correctness ≥ 90%, Abstention = 100%, 0 PII leaks |
| 3. Workflow & Hardening | W6–W8 | M05 HITL approval, M06 rollback rehearsal | Rollback passed, Security review conditional pass |
| 4. Shadow & Limited Pilot | W9–W10 | 20 analysts in shadow/assisted mode | ≥ 4 min saved on adopted cases, 0 SEV-1 incidents |
| 5. Handoff & Scale Decision | W11–W12 | Runbook training, ROI readout, Go/No-Go | Client Ops signs handoff checklist |

*Java Parallel:* Treat each stage gate like a Maven/Gradle CI release gate—if integration tests or security scans fail, promotion to the next environment halts automatically.

## Where It Fails

Treating "Week 9 Go-Live" as a fixed date rather than a quality-gated milestone. Shipping before evaluation and rollback pass creates a public trust failure that kills adoption.

## Exercise

Review [`../deliverables/twelve-week-plan.md`](../deliverables/twelve-week-plan.md) and list the two external client dependencies that could delay Gate 2 if not started in Week 1.
