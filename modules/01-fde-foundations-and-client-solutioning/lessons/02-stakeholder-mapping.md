# L02 — Stakeholder Mapping & Decision Rights

## Client Decision

Four Meridian Retail Bank leaders want contradictory things from the Card-Dispute Assistant: Operations wants speed, Compliance wants zero uncited claims, Platform Engineering wants zero PII in logs, and Finance wants break-even inside 12 months. Who has veto power, who signs off on the pilot, and how do you prevent late-stage vetoes?

## Terminology & First Principles

- **Influence / Interest Matrix:** Plots stakeholders by their authority to block or fund the pilot (**Influence**) vs. their daily operational stake (**Interest**).
- **RACI Decision Matrix:** Assigns exactly one **Accountable (A)** owner per decision (never two, or ownership blurs), alongside **Responsible (R)**, **Consulted (C)**, and **Informed (I)** roles.
- **Veto Power vs. Advisory Input:** In regulated banking, Risk/Compliance and InfoSec hold **hard veto gates** even if they do not attend daily standups.

*Java / Spring Boot Parallel:* Think of stakeholder mapping like identifying every downstream consumer and API gateway approver before changing a shared Kafka topic schema—missing the InfoSec or DBA reviewer doesn't save time; it guarantees a production release block in Week 8.

### Stakeholder Influence vs. Engagement Architecture

```mermaid
quadrantChart
    title "Meridian Stakeholder Influence vs. Interest"
    x-axis "Low Daily Interest" --> "High Daily Interest"
    y-axis "Low Decision Influence" --> "High Decision Influence"
    quadrant-1 "Manage Closely (Co-Design & Gate Sign-Off)"
    quadrant-2 "Keep Satisfied (Formal Gates & Risk Packs)"
    quadrant-3 "Monitor (Milestone Broadcasts)"
    quadrant-4 "Keep Informed (Floor Champions & Feedback)"
    "Head of Dispute Ops (Sponsor)": [0.85, 0.90]
    "CFO / Finance": [0.30, 0.92]
    "Chief Risk Officer & DPO": [0.35, 0.95]
    "VP Platform Eng": [0.65, 0.80]
    "Senior Reviewers": [0.88, 0.55]
    "Frontline Analysts": [0.92, 0.25]
```

## Worked Example — Resolving Conflicting Priorities

- **Input:** Operations demands *"auto-write CRM notes to save 6 minutes,"* while Compliance demands *"zero unreviewed AI text in customer records."*
- **Step 1 (Check Decision Rights):** In `deliverables/stakeholder-map.csv`, Compliance is **Accountable (A)** for regulatory write policy; Operations is **Accountable (A)** for pilot adoption metrics.
- **Step 2 (Synthesize Design):** Keep mandatory human-in-the-loop approval (`approval_required: true`, `case_note_written: false` until `REV-SENIOR-01` approves), while embedding the draft directly in the CRM panel so analysts still save ≥ 4.0 net minutes.
- **Output:** Both gates pass—Compliance signs Gate 1 because zero unapproved writes occur, and Operations signs Gate 1 because net time savings remain above the 4.0-minute target.

## Where It Fails & Anti-Patterns

1. **Ignoring Silent Veto Holders:** Treating the DPO or InfoSec as "Inform Only" until Week 8, triggering an immediate deployment freeze.
2. **Multiple "Accountable" Owners:** Listing both Ops and Platform Eng as `A` for policy index updates—when `POL-DEMO v2` drops, neither team updates it.
3. **Skipping Frontline Analysts:** Designing exclusively with VPs without interviewing analysts who actually handle `CASE-0042` every hour.

## Hands-On Exercise

Open [`../deliverables/stakeholder-map.csv`](../deliverables/stakeholder-map.csv), identify the single Accountable (`A`) owner for Pilot Go-Live vs. Production Data Access (`CTL-07`), and verify why splitting them is intentional. Compare with [`../deliverables/discovery-decisions.md`](../deliverables/discovery-decisions.md).
