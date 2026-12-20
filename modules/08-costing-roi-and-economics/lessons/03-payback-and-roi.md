# L03 — Payback, Cash Flow & 18-Month ROI

## Client Decision

Meridian's Finance Committee requires every operational AI investment to break even within 12 months and deliver at least 20% 18-month ROI under base-case assumptions. Does the Card-Dispute Assistant qualify?

## Formulas & Worked Verification (Steady-State Base Case)

Given:
- Month-0 Setup ($C_0$) = INR 300,000
- Monthly Recurring Cost ($C_m$) = INR 30,000
- Monthly Realized Benefit ($B_m$) = INR 60,000

1. **Net Operating Benefit per Month:**
   $$N_m = B_m - C_m = 60,000 - 30,000 = \text{INR } 30,000/\text{mo}$$
2. **Simple Payback Period:**
   $$\text{Payback} = \frac{C_0}{N_m} = \frac{300,000}{30,000} = 10\text{ months (end of Month 10)}$$
3. **18-Month Cumulative Totals:**
   - Total Realized Benefit = $18 \times 60,000 = \text{INR } 1,080,000$
   - Total Cost = $300,000 + (18 \times 30,000) = \text{INR } 840,000$
   - Net Benefit = $1,080,000 - 840,000 = \text{INR } 240,000$
4. **18-Month ROI (%):**
   $$\text{ROI}_{18} = \frac{\text{Net Benefit}}{\text{Total Cost}} \times 100 = \frac{240,000}{840,000} \times 100 = 28.57\%$$

## Decision Interpretation

Under steady-state assumptions, the project breaks even at the **end of Month 10** (≤ 12-month hurdle) and achieves **28.57% ROI** (≥ 20% hurdle). However, Lesson 04 tests what happens when adoption ramps up gradually in Months 1–3.

## Exercise

Run `python3 modules/08-costing-roi-and-economics/deliverables/calculator.py` and confirm Month 10 cumulative net cash flow equals `0.0` in `deliverables/cash-flow.csv`.
