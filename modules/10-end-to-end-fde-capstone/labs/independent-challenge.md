# Independent Challenge — Adapting the Capstone to a New Client Domain

## Scenario

You are now deployed to a new enterprise client: **Apex Health Insurance** (synthetic), where claims analysts spend 22 minutes per pre-authorization appeal checking shifting coverage policies.

## Your Tasks

1. Draft a 1-page `executive-summary.md` and `final-recommendation.md` tailored to Apex Health Insurance that:
   - Maps HIPAA PHI requirements (which were N/A in Meridian Retail Bank) into the Data Inventory and Applicability Matrix.
   - Re-computes 18-month ROI and payback using `calculator.py` with `monthly_cases = 4_000`, `adoption_rate = 0.55`, `net_minutes_saved_per_case = 6.0`, `cost_per_minute_inr = 8.0`, `cash_realization_rate = 0.50`, `monthly_recurring_cost_inr = 40_000`, `setup_cost_month0_inr = 400_000`.
   - Defines a domain-appropriate stop-loss gate and clinical/compliance reviewer sign-off rule.
2. Self-score your adaptation against `deliverables/scorecard.csv` (`40 / 30 / 30`).

## Pass Criteria

- Correctly updates regulatory applicability (HIPAA = Yes) without claiming legal compliance from unit tests.
- Financial math matches `calculator.py` output exactly.
