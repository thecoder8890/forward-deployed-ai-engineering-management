# L06 — Engagement Scoping, Exclusions & Acceptance Criteria

## Client Decision

Before Engineering writes code in Module 02–03, Meridian's Sponsor asks for a one-page Problem Statement & Pilot Charter that locks what is **in scope**, what is **explicitly excluded**, and the exact **stop/sign-off criteria** so the engagement cannot drift endlessly.

## Terminology & First Principles

A production-grade FDE **Pilot Charter** is a binding engineering contract containing six non-negotiable blocks:
1. **Bounded Scope:** Specific user cohort (20 retail card-dispute analysts), specific policy corpus (`POL-DEMO` v2, `POL-TIMELINE` v1), specific canonical cases (`CASE-0042` & `CASE-0043`).
2. **Explicit Exclusions (Non-Goals):** Zero fund movement, zero automated provisional credits, zero customer-facing chatbot, zero wire-transfer fraud in Phase 1.
3. **Baseline + Target + Guardrails:** Reproducible from `m01_tickets.csv` (`18.42 min` baseline → `≥ 4.0 net min` saved; guardrails non-regressing).
4. **Data Owners & Assumptions:** Named stewards for CRM events and policy PDFs.
5. **Stop-Loss / Kill Criteria:** Conditions that immediately pause the pilot (any PII exposure, unauthorized CRM write, or abstention < 95%).
6. **Sign-Off Authority:** Named Sponsor + Risk/Compliance approvers.

### Scope Boundary & Gate Contract

```mermaid
flowchart LR
    subgraph IN["In Scope (Phase 1 Pilot)"]
        I1["20 Retail Card Analysts"]
        I2["POL-DEMO v2 & POL-TIMELINE v1"]
        I3["Cited Draft + Missing Evidence"]
        I4["Mandatory HITL Note Approval"]
    end
    subgraph OUT["Explicitly Excluded (Phase 2 / CR)"]
        O1["Automated Provisional Credits"]
        O2["Wire-Transfer Fraud Policies"]
        O3["Direct Customer-Facing Chat"]
        O4["EU/EEA Cardholder PII"]
    end
    IN --> GATE{"Gate 1 Acceptance Test:<br/>Can a 2nd team recompute every metric<br/>& identify the pilot approver?"}
    GATE -->|"Pass"| M02["Proceed to Module 02 Architecture"]
    GATE -->|"Fail"| FIX["Clarify Charter & Metric Dictionary"]
```

## Worked Example — Acceptance Test Walkthrough

- **Test Question:** *"Hand `problem-statement.md`, `metric-dictionary.csv`, and `stakeholder-map.csv` to a second engineer who was not in the meeting. Can they compute every baseline metric from `m01_tickets.csv` and name who approves the pilot?"*
- **Verification:**
  - Numerator/denominator formulas in `metric-dictionary.csv` reproduce `18.42 min`, `13.00 min`, `26.00 min`, `33.33%`, `16.67%`, and `18.18%` identically.
  - `stakeholder-map.csv` names Head of Dispute Operations as Pilot Sponsor (`A`) and Compliance/Risk as Governance Veto (`A`).
- **Result:** Acceptance test **PASSES**—ready to enter Module 02.

## Where It Fails & Anti-Patterns

1. **Missing "Out of Scope" List:** If exclusions aren't written down in Week 1, stakeholders assume automated refunds and wire fraud are included for free.
2. **Qualitative Goals ("Improve analyst happiness"):** Impossible to audit in Module 08's CFO ROI review.

## Hands-On Exercise

Compare [`../labs/template-charter.md`](../labs/template-charter.md) with [`../labs/completed-charter.md`](../labs/completed-charter.md) and [`../deliverables/problem-statement.md`](../deliverables/problem-statement.md), then verify all 6 charter blocks are present before starting Module 02.
