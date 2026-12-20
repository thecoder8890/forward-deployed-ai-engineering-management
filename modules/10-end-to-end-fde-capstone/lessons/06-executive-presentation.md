# L06 — Executive Presentation & Scale Decision

## Client Decision

How do you close the capstone with an unambiguous Go / Conditional-Go / No-Go recommendation that protects both Meridian Retail Bank and the FDE team?

## The Three-Part Closing Decision Matrix

| Decision Option | When to Recommend | Required Sponsor Sign-Off |
| :--- | :--- | :--- |
| **Go (Unconditional)** | Live DPO/Legal DPA signed + cloud CI/Docker verified + Gate 5 pilot metrics met | CFO + CRO + Head of Cards |
| **Conditional Go (Current Recommendation)** | All local technical, eval, rollback, security, and ROI gates passed; live DPO (`CTL-07`) & cloud CI pending | Approve Phase 1 pilot setup (`INR 300,000`) conditioned on DPO sign-off & Week 10 stop-loss |
| **No-Go / Pause** | Abstention < 95%, PII leak unresolved, or Conservative ROI risk unacceptable without Gate 5 stop-loss | Halt scaling; remediate root cause |

## Final Self-Audit Before Presenting

Verify `deliverables/scorecard.csv` sums cleanly to **100 points** (`40` Technical + `30` Communication + `30` Economics) and that no untested command or unverified external source is claimed as verified.

## Exercise

Review [`../deliverables/final-recommendation.md`](../deliverables/final-recommendation.md) and [`../assessment/solutions.md`](../assessment/solutions.md) to compare a passing capstone submission against common deduction traps.
