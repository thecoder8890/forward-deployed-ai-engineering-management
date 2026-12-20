# Problem Statement & Engagement Charter — Meridian Retail Bank *(Fictional)*

- **Engagement:** Card-Dispute Support Assistant (Bounded Pilot)
- **Canonical Verification Cases:** `CASE-0042` (pending vs. settled pair under `POL-DEMO` v2 s4.2), `CASE-0043` (missing policy abstention)
- **Approvers:** VP of Card Operations (Business Sponsor, Accountable) & Head of Retail Banking Compliance (Governance Veto, Accountable)

## Problem Statement
Card-dispute support analysts spend **18.42 minutes** mean active touch time per ticket (`13.00 min` standard, `26.00 min` complex across `n=12` sampled tickets in `shared/data/m01_tickets.csv`). `16.67%` of tickets contain unsupported or superseded-policy recommendations, and `18.18%` of closed tickets (`2/11`) are reopened within 14 days. Root-cause analysis shows two distinct bottlenecks: (1) missing customer evidence at intake (fixable via intake form) and (2) manual policy-version lookup and inconsistent evidence checklists (addressable via grounded retrieval + structured drafting).

## Scope & Explicit Exclusions
- **In Scope:** Ingest redacted transaction summaries; retrieve effective policy version as of case date; cite exact policy ID, version, and section; list missing evidence; draft proposed CRM case note gated by human reviewer approval.
- **Out of Scope (Hard Exclusions):** Issuing refunds or provisional credits, altering ledger balances, writing CRM notes without reviewer approval, processing raw PAN/CVV/unredacted PII, handling non-card payment rails (UPI/wire/crypto).

## Targets, Guardrails & Stop Criteria
- **Target (`MET-01`):** Reduce stratified active touch time by ≥20% (≥4 net minutes saved on adopted cases).
- **Guardrails:** `MET-03` unsupported recommendations ≤2%; `MET-04` reopening rate ≤18.18%; **0** unapproved CRM writes.
- **Stop / Rollback Triggers:** (1) Any unapproved CRM write, (2) `MET-04` rises >3 pp above baseline for 2 consecutive weeks, (3) p95 assistant latency exceeds 5s during peak hours, or (4) policy index lags >24 hours behind an effective policy change.
