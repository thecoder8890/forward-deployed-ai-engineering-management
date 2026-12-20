# Module 08 Assessment (40 Points)

- **Passing Threshold:** 32 / 40 (80%)
- **Breakdown:** 8 MCQs (8 pts) + 3 Scenario Questions (12 pts) + 1 Practical Task (20 pts)

---

## Part A — Multiple Choice (1 point each, 8 points total)

1. **With 10,000 monthly cases, 60% adoption, and 4 net minutes saved per adopted case, how many analyst hours are released per month?**
   - A. 240 hours
   - B. 400 hours
   - C. 600 hours
   - D. 2,400 hours

2. **Why must an AI business case separate "capacity released" from "realized cash benefit"?**
   - A. Because fractional minutes freed across many analysts do not automatically convert 1:1 into payroll cash reductions.
   - B. Because capacity released is measured in INR while cash is measured in minutes.
   - C. Because cloud providers charge extra for capacity released.
   - D. Finance teams prefer larger headline numbers.

3. **In the canonical Meridian base case (INR 60,000/mo realized benefit, INR 30,000/mo recurring cost, INR 300,000 Month-0 setup), when does payback occur?**
   - A. End of Month 5
   - B. End of Month 10
   - C. End of Month 12
   - D. End of Month 18

4. **What is the 18-month ROI in the canonical steady-state base case (INR 1,080,000 benefit vs. INR 840,000 total cost)?**
   - A. 21.43%
   - B. 28.57%
   - C. 50.00%
   - D. 128.57%

5. **How does adding a 3-month adoption ramp-up (20%, 40%, 60%) affect the base case?**
   - A. It increases 18-month ROI to 35%.
   - B. It shifts payback from Month 10 to Month 12 and lowers 18-month ROI to 21.43%.
   - C. It has zero impact on cumulative cash flow.
   - D. It eliminates Month-0 setup cost.

6. **Which cost is most commonly forgotten in enterprise AI recurring OpEx budgets?**
   - A. Initial laptop purchases
   - B. Ongoing SME evaluation curation, policy re-indexing, and monitoring maintenance
   - C. Python standard library licensing fees
   - D. Office rent

7. **If `setup_cost_month0_inr = 0` and `monthly_recurring_cost_inr = 0`, what should a well-written ROI calculator return for `roi_pct`?**
   - A. Crash with `ZeroDivisionError`
   - B. Return `100.0`
   - C. Return `None` (undefined division by zero) gracefully
   - D. Return `-100.0`

8. **Why is pure Outcome Gainshare risky for a brand-new 12-week AI pilot?**
   - A. It is illegal in banking.
   - B. Without a pre-agreed baseline and audited cash-realization rule, client and vendor easily dispute how much savings the AI caused.
   - C. It cannot be expressed in INR.
   - D. It requires zero engineering effort.

---

## Part B — Scenario Questions (4 points each, 12 points total)

9. **CFO Realization Challenge:** The CFO insists on testing a `35%` cash realization rate instead of `50%` (holding all other base steady-state inputs constant). Compute the new monthly realized benefit, net operating benefit, and 18-month net benefit, and state your recommendation.
10. **Token Cost Explosion:** At 6,000 adopted cases/month, a developer switches from top-3 chunks to passing a full 30-page PDF, pushing variable inference cost from INR 1.67/case to INR 6.00/case. Quantify the monthly OpEx increase and explain two technical fixes.
11. **Stop-Loss Governance:** Explain why including an ROI-negative `Conservative` scenario (`-45.36%`) in `investment-memo.md` actually *strengthens* your chance of winning executive approval.

---

## Part C — Practical Task (20 points)

Run `deliverables/calculator.py` and `tests/test_calculator.py`, then add a new scenario (`volume_growth`) where `monthly_cases = 15_000` and `monthly_recurring_cost_inr = 38_000` (higher token/hosting spend), compute its payback and 18-month ROI, and verify with a unit test. See [solutions.md](./solutions.md) for the scoring rubric.
