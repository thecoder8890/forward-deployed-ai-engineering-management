# Completed Engagement Charter — Meridian Card-Dispute Support Assistant *(Fictional)*

- **Project Name:** Meridian Retail Bank Card-Dispute Support Assistant (Pilot)
- **Sponsor (Accountable for Business Outcome):** VP of Card Operations
- **Compliance / Governance Approver (Veto Authority):** Head of Retail Banking Compliance
- **Date:** 2026-03-15

## 1. Problem Statement
Meridian's card-dispute analysts spend a baseline mean of **18.42 minutes** of active touch time per ticket (`13.00 min` standard, `26.00 min` complex across `n=12` sampled tickets in `m01_tickets.csv`), with **16.67%** unsupported recommendations and an **18.18%** reopening rate (`2/11` closed tickets) driven largely by confusion between active (`POL-DEMO` v2) and superseded (v1) policies and missing evidence checks.

## 2. Target Users & Scope
- **In Scope:** 15 pilot dispute analysts + 3 senior reviewers; read redacted case summary; retrieve active versioned policy with section citation; list missing evidence; draft proposed CRM case note requiring explicit reviewer approval.
- **Explicitly Out of Scope:** Issuing refunds or provisional credits, altering account balances, autonomous CRM writes without reviewer approval, processing unredacted PAN/CVV numbers, non-card payment rails (UPI/wire).

## 3. Baseline & Target Metrics

| Metric ID | Name | Formula (Numerator / Denominator) | Baseline | Pilot Target | Owner |
|---|---|---|---|---|---|
| MET-01 | Stratified Active Touch Time | `sum(active_touch_min) / count(valid tickets)` by complexity | 13.00m std / 26.00m cmp | ≥20% reduction per tier | Support Lead |
| MET-02 | Escalation Rate | `escalated_tickets / total_tickets` | 33.33% (4/12) | ≤25% | Support Lead |
| MET-03 | Unsupported Rec Rate *(Guardrail)* | `uncited_or_superseded_tickets / audited_tickets` | 16.67% (2/12) | ≤2.0% | Compliance Lead |
| MET-04 | 14-Day Reopening Rate *(Guardrail)* | `reopened_closed_tickets / closed_tickets` | 18.18% (2/11) | ≤18.18% (no regression) | VP Operations |

## 4. Assumptions, Dependencies & Data Owners
- **Data Owners:** CRM Platform Lead (redacted case summaries); Compliance Lead (versioned policy corpus).
- **Key Assumptions:** Analysts adopt assistant on ≥60% of eligible cases; `TKT-005`-style missing `closed_at` records are quarantined and excluded from closed-ticket denominators.
- **External Dependencies:** Read-only CRM API sandbox by Week 3; reviewer approval endpoint by Week 6.

## 5. Acceptance & Stop Criteria
- **Pilot Entry Gate:** ≥95% citation accuracy on 24-case held-out benchmark; 0 unauthorized CRM writes; independent team reproduces `MET-01..04`.
- **Pilot Stop / Rollback Trigger:** Reopening rate (`MET-04`) increases >3 percentage points above baseline for 2 consecutive weeks, any unapproved write occurs, or policy index lags >24h behind an active policy change.
- **Sign-Off Authority:** Joint written approval from VP of Card Operations + Head of Retail Banking Compliance.
