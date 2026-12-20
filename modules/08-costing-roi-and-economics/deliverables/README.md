# Module 08 Deliverables — Costing, ROI & AI Economics

## Submission Guide

1. **[assumptions.csv](./assumptions.csv)** — Single source of truth for every financial and operational input parameter.
2. **[calculator.py](./calculator.py)** — Deterministic Python stdlib ROI & cash-flow generator (`python3 modules/08-costing-roi-and-economics/deliverables/calculator.py`).
3. **[cash-flow.csv](./cash-flow.csv)** — Generated Month 0–18 steady-state cash flow showing break-even at end of Month 10.
4. **[scenarios.csv](./scenarios.csv)** — Generated comparison across Steady-State Base, Ramp-Up Base, Conservative, and Optimistic cases.
5. **[pricing-comparison.md](./pricing-comparison.md)** — Commercial contract model trade-offs.
6. **[investment-memo.md](./investment-memo.md)** — Executive CFO memo with capacity vs. cash separation and stop-loss gate.

## Acceptance Checklist

- [ ] `calculator.py` produces exact steady-state totals: 400 hrs/mo released, INR 60,000/mo realized benefit, Month-10 payback, INR 1,080,000 18-month benefit, INR 840,000 cost, INR 240,000 net benefit, `28.57%` ROI.
- [ ] Ramp-up, conservative, optimistic, zero-adoption, and zero-cost edge cases all pass in `tests/test_calculator.py`.
- [ ] `investment-memo.md` distinguishes capacity released from realized cash benefit and includes a stop-loss condition.

*Passed forward:* Verified financial tables feed [Module 10: End-to-End FDE Capstone](../../10-end-to-end-fde-capstone/README.md).
