# Case Study — Defending the Meridian Dispute Assistant ROI to the CFO

> **Teaching Scenario Notice:** Meridian Retail Bank, INR rates, and CFO comments are synthetic teaching materials.

## Baseline & Challenge

During the Week 11 investment review, an earlier draft pitch claimed `100%` cash realization on `11.4` theoretical minutes saved per dispute (projecting over INR 3.5M in annual savings). The CFO immediately challenged the model: *"We are not laying off 25 analysts next Monday, and reviewers still have to check every draft."*

## FDE Reset

The FDE rebuilt the business case around four auditable guardrails in `deliverables/calculator.py`:
1. **Net Savings After HITL:** Reduced time saved from `11.4` theoretical minutes to `4.0` conservative net minutes.
2. **Capacity vs. Cash Separation:** Reported `400 hrs/mo` capacity released separately from `INR 60,000/mo` realized cash (`50%` realization).
3. **Full Cost Boundary:** Included Month-0 setup (`INR 300,000`) plus monthly hosting, token cap, and SME eval maintenance (`INR 30,000/mo`).
4. **Downside Transparency:** Included the `Conservative` scenario (`-45.36%` ROI) paired with a hard Week 10 Gate 5 stop-loss.

## Outcome

Even under the 3-month adoption ramp-up (`20% → 40% → 60%`), the model broke even in **Month 12** with **21.43% 18-month ROI** (`28.57%` steady-state), earning CFO approval for Phase 1.
