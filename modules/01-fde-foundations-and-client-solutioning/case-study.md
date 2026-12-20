# Case Study: From Vague AI Request to Bounded Enterprise Discovery

> **Provenance Notice:** The Palantir FDE model summary reflects publicly documented company career descriptions. All Meridian Retail Bank, Telecom Churn, and Commercial Bank AML figures, ticket counts, and stakeholder quotes below are **fictional teaching scenarios**.

## Documented Industry Context (Publicly Verifiable)
Enterprise software vendors—most visibly Palantir Technologies through its Forward Deployed Software Engineer (FDSE) model—distinguished embedded engineering from management consulting by placing engineers directly with customer teams to integrate data, build operational workflows on top of a core platform, and measure success by live adoption rather than slide decks.

## Fictional Client Scenario: Meridian Retail Bank Card Disputes

- **Client:** Meridian Retail Bank (fictional retail bank processing 10,000 card disputes/month).
- **Users:** 45 card-dispute analysts and 6 senior reviewers using a Spring Boot CRM.
- **Baseline *(simulated from `m01_tickets.csv`)*:** Mean active touch time `18.42 min` (`13.00 min` standard / `26.00 min` complex); `33.33%` escalation; `16.67%` unsupported recommendations; `18.18%` reopening rate.
- **Constraints:** No autonomous refunds; mandatory human reviewer sign-off before CRM writes; zero raw PAN/email leakage outside bank VPC; nightly CRM batch window causes occasional 503 errors.

### Alternatives Evaluated
1. **Autonomous auto-resolution bot (Rejected):** Violates compliance authority limits and risks erroneous financial adjustments.
2. **Static keyword search portal only (Partial):** Cheap to deploy, but fails to enforce policy effective dates (`POL-DEMO` v2 vs. v1) or generate structured missing-evidence checklists.
3. **Intake checklist + Grounded Policy & Draft Assistant with HITL (Recommended):** Combines a deterministic intake improvement with a version-aware RAG drafting assistant gated by human approval.

### Trade-offs & Measurable Impact *(Hypothetical Target)*
- **Trade-off:** Adding mandatory human approval adds ~1 minute of reviewer touch time per case, reducing theoretical maximum speed—but eliminates unauthorized writes and cuts policy-error reopenings.
- **Target impact:** 4 net minutes saved per adopted case (fed into Module 08 economic model) while driving unsupported recommendations from `16.67%` down to `≤2%`.
