# Module 08: Costing, ROI & AI Economics

- **Duration:** 10 hours (4h guided reading + 4h applied work & labs + 2h assessment)
- **Prerequisites:** [Module 07: AI Process Engineering & Project Planning](../07-process-engineering-and-project-planning/README.md).
- **Previous:** [Module 07](../07-process-engineering-and-project-planning/README.md) | **Next:** [Module 09: AI Security, Compliance & Governance](../09-security-compliance-and-governance/README.md)

## Measurable Learning Outcomes

1. Separate one-time setup costs (Month 0) from monthly recurring run costs (tokens/inference, hosting, observability, SME maintenance).
2. Distinguish **capacity released** (analyst hours freed) from **realized cash benefit** (cost avoided or redeployed budget) so CFO reviews do not reject inflated ROI claims.
3. Build a deterministic Python ROI and cash-flow calculator (`deliverables/calculator.py`) covering steady-state, adoption ramp-up, sensitivity scenarios, and edge cases.
4. Calculate payback period, 18-month cumulative net benefit, and ROI percentage with exact unit hygiene.
5. Compare engagement pricing models (Time & Materials, Fixed-Fee Milestone, Managed AI Subscription, Gainshare) against client risk appetite.
6. Write an executive investment memo with explicit assumptions, downside protection, and a clear Go/No-Go funding request.

## Ordered Lesson Sequence

1. [L01 — Cost Boundaries (Setup vs. Recurring)](./lessons/01-cost-boundaries.md)
2. [L02 — Capacity Released vs. Realized Cash](./lessons/02-capacity-vs-cash.md)
3. [L03 — Payback, Cash Flow & 18-Month ROI](./lessons/03-payback-and-roi.md)
4. [L04 — Adoption Ramp-Up & Sensitivity Analysis](./lessons/04-ramp-up-and-sensitivity.md)
5. [L05 — Token & Infrastructure Unit Economics](./lessons/05-unit-economics.md)
6. [L06 — Enterprise Engagement Pricing Models](./lessons/06-engagement-pricing.md)

## Labs, Code, Case Study & Assessment

- **Labs:** [Guided Lab](./labs/guided-lab.md) | [Independent Challenge](./labs/independent-challenge.md)
- **Code & Tests:** [`deliverables/calculator.py`](./deliverables/calculator.py) | [`tests/test_calculator.py`](./tests/test_calculator.py)
- **Case Study:** [Defending the Meridian Dispute Assistant ROI to the CFO](./case-study.md)
- **Assessment (40 pts):** [Questions](./assessment/questions.md) | [Solutions & Rubric](./assessment/solutions.md)
- **Review & Sources:** [One-Page Revision](./revision.md) | [References](./references.md)

## Final Deliverables (`deliverables/`)

- [Deliverables Guide & Acceptance Checklist](./deliverables/README.md)
- [assumptions.csv](./deliverables/assumptions.csv) | [cash-flow.csv](./deliverables/cash-flow.csv) | [scenarios.csv](./deliverables/scenarios.csv) | [pricing-comparison.md](./deliverables/pricing-comparison.md) | [calculator.py](./deliverables/calculator.py) | [investment-memo.md](./deliverables/investment-memo.md)

*Outputs passed forward:* Verified financial model and scenario table feed [Module 10: End-to-End FDE Capstone](../10-end-to-end-fde-capstone/README.md) (30% Economic Case weight).

## Completion Checklist

- [ ] Read L01–L06 and verified the steady-state 18-month ROI (`28.57%`) and Month-10 payback math by hand.
- [ ] Ran `python3 modules/08-costing-roi-and-economics/deliverables/calculator.py` to regenerate `cash-flow.csv` and `scenarios.csv`.
- [ ] Ran `python3 -m unittest discover -s modules/08-costing-roi-and-economics/tests -p "test_*.py" -v`.
- [ ] Scored at least 32/40 on the Module 08 assessment.
