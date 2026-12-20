# Change Request CR-01 — Wire-Fraud & Automated Provisional Credit

- **Request ID:** `CR-01`
- **Submitted:** Week 6 (Simulated)
- **Requester:** Head of Cards, Meridian Retail Bank
- **Requested Addition:** Expand the pilot scope to cover wire-transfer fraud policies and allow the assistant to automatically issue provisional credits up to INR 5,000.

## Impact Analysis

| Dimension | Baseline Pilot Scope | With `CR-01` Absorbed | Delta |
| :--- | :--- | :--- | :--- |
| Target Go-Live | Week 9 (Assisted Pilot) | Week 14 | **+5 weeks** |
| Risk / Regulatory Tier | Advisory only (`case_note_written` requires HITL) | Direct financial ledger mutation | **High (new Legal & Audit review)** |
| Required Engineering Effort | 39 story points remaining | 52 story points remaining | **+13 story points** |
| Evaluation Dataset | 24 card-dispute cases | 48+ cases (card + wire fraud) | **+24 SME-labeled cases** |

## Options & Recommendation

- **Option A (Recommended):** Defer `CR-01` to Phase 2. Preserve the Week 9 pilot launch to validate the 4.0-minute handling-time savings and 60% adoption target on card disputes first.
- **Option B:** Approve `CR-01` now, formally move Pilot Launch to Week 14, and authorize additional Phase 1 budget plus 40 hours of Legal/Compliance review.

**Decision Required:** Executive Sponsor sign-off on Option A or Option B by Friday of Week 6.
