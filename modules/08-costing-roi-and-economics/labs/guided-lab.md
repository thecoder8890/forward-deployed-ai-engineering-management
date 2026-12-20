# Guided Lab — Verifying Deterministic ROI, Payback & Sensitivity

## Goal

Run the deterministic Python ROI calculator, verify the canonical Month-10 payback and `28.57%` 18-month ROI, inspect adoption ramp-up impact, and test edge cases.

## Commands (from Repository Root)

1. **Run the calculator to regenerate CSV deliverables:**
   ```bash
   python3 modules/08-costing-roi-and-economics/deliverables/calculator.py
   ```
2. **Inspect `deliverables/cash-flow.csv` and `deliverables/scenarios.csv`:**
   - Verify Month 0 cumulative net = `-300000.0`, Month 10 cumulative net = `0.0`, Month 18 cumulative net = `240000.0`.
   - Confirm `base_with_ramp_up` shifts payback to Month 12 (`21.43%` ROI).
3. **Run unit tests:**
   ```bash
   python3 -m unittest discover -s modules/08-costing-roi-and-economics/tests -p "test_*.py" -v
   ```

## Pass Criteria

- All 4 tests in `tests/test_calculator.py` pass.
- `scenarios.csv` and `investment-memo.md` match `calculator.py` output to two decimal places.
