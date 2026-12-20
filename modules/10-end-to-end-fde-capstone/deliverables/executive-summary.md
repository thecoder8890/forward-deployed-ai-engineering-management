# Executive Summary — Meridian Card-Dispute Support Assistant

## Recommendation

Grant **Conditional Approval** for Phase 1 implementation (**INR 300,000** Month-0 setup + **INR 30,000/month** recurring OpEx cap) to deploy the Card-Dispute Support Assistant to a **20-analyst assisted pilot**, subject to formal DPO sign-off (`CTL-07`) and Week 10 Gate 5 stop-loss review.

## Verified Evidence Summary

- **Operational Problem (M01/M07):** Analysts spend a mean of **18.42 minutes** per dispute (`m01_tickets.csv`) with `33.33%` escalations and `16.67%` unsupported recommendations. Conservative pilot target: **4.0 net minutes saved** per adopted case after mandatory human review.
- **Technical Quality & Safety (M03–M06, M09):**
  - Data pipeline reconciles `30 = 24 + 3 + 3` with zero PII leakage and full v1/v2 policy retention.
  - 24-case evaluation achieves **100% recall@3**, **94.44% citation correctness**, **100% appropriate abstention** (`CASE-0043`), and **0 forbidden violations**.
  - Human-in-the-loop workflow enforces RBAC, Separation of Duties, tenant isolation, idempotent CRM writes, indirect prompt-injection quarantine, and automated Release A/B/A rollback (`PASSED`).
- **Financial Case (M08):**
  - Releases **400 analyst hours/month** at 60% adoption (`10,000` cases/mo); applying a conservative **50% cash realization factor** yields **INR 60,000/month** realized cash benefit (**INR 30,000/month** net operating benefit).
  - **Payback:** End of **Month 10** steady-state (**Month 12** with 3-month ramp-up).
  - **18-Month ROI:** **28.57%** steady-state (`INR 240,000` net benefit) / **21.43%** with ramp-up (`INR 180,000` net benefit).
  - **Downside Protection:** Conservative scenario (`-45.36%` ROI) is bounded by a hard Week 10 Gate 5 stop-loss.

## Transparent Scope Boundaries

Local verification uses Python stdlib with deterministic offline fixtures. Docker build, live cloud `terraform apply`, PySpark cluster execution, live LLM API tuning, and formal Legal/DPO production DPA sign-off (`CTL-07`) remain pending execution in Meridian's enterprise environment.
