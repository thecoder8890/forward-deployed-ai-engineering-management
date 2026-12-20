# L06: Scope and Acceptance

**Client decision:** Before committing 12 weeks of engineering effort, Meridian's Sponsor and Compliance Lead ask for a one-page engagement charter they can sign. You must define exactly what the pilot will do, what it will *never* do, how success is tested, and what conditions force a stop.

## Prerequisites & Glossary
- Completed [L01](./01-forward-deployed-role.md)–[L05](./05-baselines-and-outcomes.md).

## Why Refund Approval Is Outside Assistant Authority
Issuing a refund or provisional credit mutates customer account balances and triggers banking ledger, fraud, and regulatory liabilities. A language model is probabilistic—even at 99% accuracy, 1% erroneous disbursements across 10,000 monthly disputes equals 100 unauthorized financial transfers per month. Therefore:
- **In scope:** Read redacted case summary, retrieve active versioned policy (`POL-DEMO` v2), cite exact section, list missing evidence, draft proposed CRM note.
- **Explicitly out of scope:** Issuing refunds/credits, modifying core ledger balances, auto-writing CRM notes without human reviewer approval, ingesting raw PAN/CVV numbers.

## Anatomy of an Auditable Engagement Charter

| Charter Element | Concrete Meridian Bank Requirement |
|---|---|
| **Target Users** | 15 Tier-1/Tier-2 card-dispute analysts + 3 senior reviewers (pilot cohort) |
| **Primary Outcome** | Reduce stratified active touch time (`MET-01`) on duplicate-charge inquiries by ≥20% (from 18.42 min baseline) |
| **Guardrails** | `MET-03` (unsupported recs) ≤ 2%; `MET-04` (14-day reopening rate) ≤ baseline (18.18%); **0** unapproved CRM writes |
| **Data Owners** | CRM Platform Lead (ticket exports); Compliance Lead (`POL-DEMO` policy repository) |
| **Acceptance Test** | Independent reviewer recomputes `MET-01..04` from `m01_tickets.csv` and verifies `CASE-0042` / `CASE-0043` contract |
| **Stop / Rollback Criteria** | Pause pilot immediately if reopening rate rises >3 pp over baseline for 2 consecutive weeks OR any unapproved write occurs |

## Where This Fails & How to Detect It
- **Failure mode:** "Boilerplate scope creep"—leaving exclusions unwritten so stakeholders assume refunds or live customer chat are included.
- **Detection signal:** During Week 6 demo, the sponsor asks "Where is the button that refunds the customer?"

## Independent Exercise
Draft two additional **stop criteria** for the Meridian Bank pilot—one operational (latency/CRM outage) and one governance-related (stale policy index)—and compare with [deliverables/problem-statement.md](../deliverables/problem-statement.md).
