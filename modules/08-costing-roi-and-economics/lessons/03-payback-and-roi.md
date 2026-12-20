# L03 — Payback Period, Cumulative Cash Flow & 18-Month ROI

## Client Decision

Meridian's Finance Committee enforces two hard investment hurdles: **simple payback ≤ 12 months** and **18-month ROI ≥ 20%** under base assumptions. Does the Card-Dispute Assistant clear both hurdles?

## Formulas & Exact Verified Base-Case Math (`deliverables/calculator.py`)

Given:
- Month-0 Setup ($C_0$) = `INR 300,000`
- Monthly Recurring OpEx ($C_m$) = `INR 30,000`
- Monthly Realized Cash Benefit ($B_m$) = `INR 60,000`

1. **Monthly Net Operating Benefit:**
   $$N_m = B_m - C_m = 60,000 - 30,000 = \mathbf{\text{INR } 30,000/\text{mo}}$$
2. **Simple Payback Period:**
   $$\text{Payback} = \frac{C_0}{N_m} = \frac{300,000}{30,000} = \mathbf{10\text{ months (end of Month 10)}}$$
3. **18-Month Totals:**
   - Total Realized Benefit: $18 \times 60,000 = \mathbf{\text{INR } 1,080,000}$
   - Total Cost: $300,000 + (18 \times 30,000) = \mathbf{\text{INR } 840,000}$
   - Cumulative Net Benefit: $1,080,000 - 840,000 = \mathbf{\text{INR } 240,000}$
4. **18-Month Return on Investment (ROI %):**
   $$\text{ROI}_{18} = \frac{\text{Net Benefit}}{\text{Total Cost}} \times 100 = \frac{240,000}{840,000} \times 100 = \mathbf{28.57\%}$$

### Cumulative Net Cash-Flow Curve (Month 0 to Month 18)

```mermaid
xychart-beta
    title "Steady-State Cumulative Net Cash Flow (INR Thousands)"
    x-axis [M0, M2, M4, M6, M8, M10, M12, M14, M16, M18]
    y-axis "Cumulative Net (INR k)" -350 --> 300
    line [-300, -240, -180, -120, -60, 0, 60, 120, 180, 240]
```

## Worked Example — Handling Edge Cases Safely (`tests/test_calculator.py`)

- **Zero Adoption (`adoption_rate = 0.0`):** Benefit = `0`, Net = `-INR 840,000`, `roi_pct = -100.0%`, `payback_month = None`.
- **Zero Cost (`C_0 = 0, C_m = 0`):** Guard against `ZeroDivisionError`—return `roi_pct = None` and `payback_month = 0`.

## Where It Fails & Anti-Patterns

1. **Dividing Benefit by Setup Cost Only (`240k / 300k = 80%`):** Artificially inflates ROI by ignoring 18 months of recurring OpEx (`INR 540,000`). Always divide Net Benefit by **Total Cost (`C_0 + H × C_m`)**.
2. **Manual Spreadsheet Formulas Without Unit Tests:** A single broken cell reference in Excel ruins CFO trust; automate cash-flow tables in Python (`calculator.py`) with deterministic unit tests.

## Hands-On Exercise

Run `python3 modules/08-costing-roi-and-economics/deliverables/calculator.py` and verify Month 10 cumulative net equals `0.0` and Month 18 equals `240000.0` in `deliverables/cash-flow.csv`.
