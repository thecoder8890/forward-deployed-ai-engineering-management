# Independent Challenge — Break-Even Threshold & Token Price Shock

## Scenario

Meridian's Finance Committee asks two stress-test questions before signing off:
1. Holding all other base parameters fixed (`10,000` cases, `4.0` min saved, `INR 5/min`, `50%` realization, `INR 30,000/mo` OpEx, `INR 300,000` setup), what is the **minimum steady-state adoption rate** required to break even within 18 months?
2. If an unoptimized LLM prompt doubles monthly recurring OpEx from `INR 30,000` to `INR 60,000`, what happens to payback and 18-month net benefit?

## Your Tasks

1. Write a small test or script calling `evaluate_economics()` from `deliverables/calculator.py` to find the exact break-even adoption rate (hint: solve $18 \times 10,000 \times a \times 4 \times 5 \times 0.50 = 840,000$).
2. Simulate the `INR 60,000/mo` OpEx shock and report the resulting 18-month net benefit.
3. Propose two architectural fixes from Module 04/06 (e.g., top-3 chunk budgeting, tiered routing) to keep monthly OpEx within `INR 30,000`.

## Pass Criteria

- Identifies exact break-even steady-state adoption (`46.67%`).
- Shows that `INR 60,000/mo` OpEx eliminates operating margin (`N_m = 0`), resulting in `-INR 300,000` 18-month net benefit and no payback.
