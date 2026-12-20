# Module 08 Assessment Solutions & Rubric

## Part A — Multiple Choice Answers (8 points)

1. **B** — $10,000 \times 0.60 \times 4 = 24,000\text{ min} / 60 = 400\text{ hrs/mo}$.
2. **A** — Freed minutes only become cash when translated into avoided overtime, deferred hiring, or reallocated budget.
3. **B** — $\text{INR } 300,000 / (\text{INR } 60,000 - \text{INR } 30,000) = 10\text{ months}$.
4. **B** — $(1,080,000 - 840,000) / 840,000 = 240,000 / 840,000 = 28.57\%$.
5. **B** — Months 1–2 generate INR 60,000 less benefit, shifting payback by 2 months to Month 12 (`180,000 / 840,000 = 21.43%`).
6. **B** — Ongoing SME eval maintenance and policy updates are mandatory to prevent drift.
7. **C** — Dividing by zero must be handled gracefully by returning `None` rather than crashing.
8. **B** — Gainshare requires an audited baseline and clear attribution rules that rarely exist before Phase 1.

## Part B — Scenario Model Answers (12 points)

9. **(4 pts)** Gross value = INR 120,000/mo. At 35% realization: monthly realized benefit = INR 42,000; net operating benefit = `42,000 - 30,000 = INR 12,000/mo`; 18-month benefit = `INR 756,000` vs. total cost `INR 840,000` → net benefit `-INR 84,000` (`-10.0%` ROI, payback 25 months). Recommendation: Do not approve unless OpEx is lowered or realization/adoption is improved.
10. **(4 pts)** Extra variable cost = `(6.00 - 1.67) × 6,000 ≈ INR 25,980/mo`, nearly wiping out the INR 30,000/mo net operating margin. Fixes: (1) restore top-3 section chunk retrieval from M03/M04; (2) route simple cases to a smaller model or deterministic pre-filter.
11. **(4 pts)** Showing the downside transparently proves the FDE understands financial risk, avoids cherry-picked hype, and gives the CFO a concrete Week 10 Gate 5 stop-loss trigger before scaling OpEx.

## Part C — Practical Task Rubric (20 points)

| Criterion | Points | Pass Standard |
| :--- | :---: | :--- |
| Canonical check & unit tests | 6 | All 4 existing tests in `test_calculator.py` pass |
| New `volume_growth` calculation | 6 | Accurately computes `600 hrs/mo`, `INR 90,000/mo` realized benefit, `INR 52,000/mo` net op benefit, Month-6 payback |
| Edge-case & unit hygiene | 4 | No division-by-zero errors; clear INR and month units |
| Executive interpretation | 4 | Explains why higher volume improves unit economics despite higher OpEx |

## Remediation Map

- **Missed Q1, Q2, Q9:** Re-read L01 and L02.
- **Missed Q3, Q4, Q5, Q7:** Re-read L03 and L04 and inspect `deliverables/calculator.py`.
- **Missed Q6, Q10:** Re-read L05.
- **Missed Q8, Q11, Part C:** Re-read L06 and `deliverables/investment-memo.md`.
