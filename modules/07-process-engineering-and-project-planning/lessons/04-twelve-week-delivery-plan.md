# L04 — Twelve-Week Client Delivery Plan & Hard Stage Gates

## Client Decision

The Executive Sponsor asks for a 12-week client roadmap where **quality and safety gates—not calendar dates—govern promotion** to live analyst traffic.

> **Schedule Separation Reminder:** This 12-week client delivery plan is for Meridian Retail Bank's pilot project. Keep it completely separate from your personal 6-month self-study calendar in [`STUDY-PLAN.md`](../../../STUDY-PLAN.md).

## Terminology & First Principles

- **Stage-Gate Delivery:** Divides the 12-week engagement into 6 two-week sprints with **6 hard Go/No-Go exit gates**. If Gate 2 (`≥ 90%` citation correctness, `100%` abstention) or Gate 4 (`rollback_rehearsal.py PASSED`) fails, traffic promotion halts automatically.
- **Rolling-Wave Planning:** Plan Sprints 1–2 in detailed task hours while keeping Sprints 5–6 at milestone level, refining detail as real pilot telemetry arrives.

### Simulated 12-Week Client Stage-Gate Roadmap

```mermaid
gantt
    title "Meridian Retail Bank — Simulated 12-Week Client Delivery Plan"
    dateFormat  YYYY-MM-DD
    axisFormat  W%W
    section Phase 1: Discover & Core
    S1 Discovery, ADR-001 & M03 Pipeline :s1, 2026-01-05, 14d
    Gate 1 Sponsor & Risk Sign-Off       :milestone, g1, after s1, 0d
    S2 M04 Grounded RAG & 24-Case Eval   :s2, after s1, 14d
    Gate 2 Citation >=90% & Abstain 100% :milestone, g2, after s2, 0d
    section Phase 2: Workflow & Hardening
    S3 M05 HITL Approval & SME Audit     :s3, after s2, 14d
    Gate 3 Zero Unapproved Writes        :milestone, g3, after s3, 0d
    S4 M06 Rollback & M09 Security Pack  :s4, after s3, 14d
    Gate 4 Rollback & Conditional InfoSec:milestone, g4, after s4, 0d
    section Phase 3: Pilot & Handoff
    S5 20-Analyst Assisted Pilot         :s5, after s4, 14d
    Gate 5 >=4m Saved & 0 SEV-1 Stop-Loss:milestone, g5, after s5, 0d
    S6 Reverse-Shadowing & ROI Readout   :s6, after s5, 14d
    Gate 6 Client Handoff & Scale Vote   :milestone, g6, after s6, 0d
```

## Worked Example — Protecting Gate 4 From CAB Lead-Time Slip

Meridian's Change Advisory Board (CAB) requires 4 weeks' advance booking for banking production changes. By booking the Week 8 CAB slot in **Week 4** (with draft `release-manifest.json` and `ADR-001`), the team avoids a 3-week idle stall between Sprint 4 and Sprint 5.

## Where It Fails & Anti-Patterns

1. **Date-Driven "Greenwashing":** Shipping to 20 analysts in Week 9 despite a broken abstention gate just to hit a PowerPoint milestone date.
2. **Late External Dependencies:** Waiting until Week 7 to request sandbox CRM credentials or InfoSec review slots.

## Hands-On Exercise

Inspect [`../deliverables/twelve-week-plan.md`](../deliverables/twelve-week-plan.md) and [`../labs/completed-plan.md`](../labs/completed-plan.md), then list all three external client dependencies that must kick off in Weeks 1–4.
