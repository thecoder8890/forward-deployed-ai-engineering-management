# L04 — Adoption Ramp-Up & Sensitivity Analysis

## Client Decision

The COO asks: *"Analysts won't hit 60% adoption on Day 1. What happens to payback and ROI if adoption ramps at 20% in Month 1, 40% in Month 2, and 60% from Month 3 onward—or if net minutes saved is only 3 minutes?"*

## Modeling Realistic Ramp-Up

In Month 1 (20% adoption):
- Minutes released = $10,000 \times 0.20 \times 4 = 8,000\text{ min}$
- Realized benefit = $8,000 \times 5 \times 0.50 = \text{INR } 20,000$
- Net cash flow = $20,000 - 30,000 = -\text{INR } 10,000$ (operating deficit during Month 1!)

In Month 2 (40% adoption):
- Realized benefit = $\text{INR } 40,000 \implies$ Net cash flow = $+\text{INR } 10,000$.

From Month 3 onward (60% adoption): $+\text{INR } 30,000/\text{mo}$.
Because Months 1–2 yield INR 60,000 less benefit than steady-state, payback shifts from **Month 10** to **Month 12**—still meeting the 12-month hurdle, while 18-month ROI adjusts to `21.43%` (`180,000 / 840,000`).

## Sensitivity Scenarios

Always present at least three cases in `deliverables/scenarios.csv`:
- **Conservative:** 45% adoption, 3.0 net min saved, 40% realization → negative ROI (proves the project must be paused if adoption or time savings miss Gate 5!).
- **Base (Steady-State & Ramp-Up):** 60% adoption, 4.0 net min saved, 50% realization → Month 10–12 payback, `21.43%`–`28.57%` ROI.
- **Optimistic:** 75% adoption, 5.0 net min saved, 60% realization → rapid payback (~Month 4).

## Exercise

Inspect `deliverables/scenarios.csv` and identify the single variable (adoption, minutes saved, or realization) that moves 18-month ROI the most per 10% change.
