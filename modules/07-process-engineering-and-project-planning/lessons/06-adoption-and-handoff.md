# L06 — Adoption and Operational Handoff

## Client Decision

A technically accurate AI system fails if analysts ignore it or if no client team owns policy updates after the FDE team rolls off in Week 12.

## Designing for Adoption & Ownership

1. **Champion Cohort:** Train 5 senior dispute analysts in Week 8 to act as floor champions and collect daily friction logs.
2. **Workflow Placement:** Embed the assistant directly inside the existing CRM case view (zero extra logins).
3. **Measured Adoption Curve:** Track weekly active analysts (`adopted_cases / total_eligible_cases`) against the 60% steady-state target used in Module 08's ROI model.
4. **RACI Handoff Matrix:**

| Operational Duty | FDE Team (W1–W12) | Client Platform Eng (Post-W12) | Client Dispute Ops (Post-W12) | Risk & Compliance |
| :--- | :---: | :---: | :---: | :---: |
| Policy PDF ingestion & re-indexing | R | **A / R** | C | I |
| Monthly 24-case eval regression run | R | **R** | **A** | C |
| SEV-1 / SEV-2 rollback execution | R | **A / R** | I | C |
| Reviewer roster (`AUTHORIZED_REVIEWERS`) | C | R | **A** | C |

*(R = Responsible, A = Accountable, C = Consulted, I = Informed)*

## Where It Fails

Handing over a 50-page wiki document on Friday of Week 12 without having the client team execute at least one live policy update and one rollback drill themselves in Week 11.

## Exercise

Review [`../deliverables/handoff.md`](../deliverables/handoff.md) and identify the three mandatory reverse-shadowing drills the client team must pass before FDE sign-off.
