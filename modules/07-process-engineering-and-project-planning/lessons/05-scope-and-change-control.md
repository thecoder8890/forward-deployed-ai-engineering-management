# L05 — Scope and Change Control

## Client Decision

In Week 6, the Head of Cards asks: *"Can we also add automated provisional credit issuance and wire-transfer fraud disputes before the Week 9 pilot?"*

## How Forward Deployed Engineers Handle Scope Creep

Never say an abrupt "no" (creates friction) and never say an uncosted "yes" (destroys the schedule and risk posture). Instead, issue a structured **Change Request (CR)** that makes trade-offs explicit:

1. **Baseline Scope:** Card-dispute advisory drafts only; no fund movement; `POL-DEMO` & `POL-TIMELINE`.
2. **Requested Change (`CR-01`):** Add wire-fraud policies + automated provisional credit API write.
3. **Impact Analysis:**
   - **Schedule:** +5 weeks (new policy corpus, new eval set, core-banking ledger integration, new Legal/Compliance sign-off).
   - **Risk:** Moves system from *advisory* to *financial transaction execution* (elevated regulatory tier).
   - **Options Presented:**
     - *Option A (Recommended):* Keep Week 9 pilot on card-dispute advisory; schedule `CR-01` for Phase 2 after pilot ROI is proven.
     - *Option B:* Absorb `CR-01` now and formally reset Pilot Launch from Week 9 to Week 14 with additional budget.

## Where It Fails

Accepting "just one small feature" verbally in Slack or a hallway chat without updating the backlog, capacity model, and Sponsor sign-off.

## Exercise

Inspect [`../deliverables/change-request.md`](../deliverables/change-request.md) and write a 3-sentence executive summary defending Option A to the Head of Cards.
