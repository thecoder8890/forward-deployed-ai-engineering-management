# Guided Lab — Executing the End-to-End Capstone Demo & Self-Audit

## Goal

Run the unified offline capstone demo (`shared/tools/run_demo.py`), verify all 6 integrated stages pass, run the repository structural validator and complete `unittest` suite, and score your package against `deliverables/scorecard.csv`.

## Step-by-Step Commands (from Repository Root)

1. **Run the unified end-to-end capstone demo:**
   ```bash
   python3 shared/tools/run_demo.py
   ```
2. **Run the complete unit test suite across all modules:**
   ```bash
   python3 -m unittest discover -s . -p "test_*.py" -v
   ```
3. **Run the repository integrity validator:**
   ```bash
   python3 shared/tools/validate_repo.py
   ```
4. **Rehearse the 10-minute executive walkthrough:**
   Follow [`../deliverables/demo-script.md`](../deliverables/demo-script.md) and [`../deliverables/pitch-outline.md`](../deliverables/pitch-outline.md), then practice 5 random objections from [`../deliverables/viva.md`](../deliverables/viva.md).

## Pass Criteria

- `run_demo.py` exits `0` with `"overall_passed": true` across M03, M04, M05, M06, M08, and M09.
- `validate_repo.py` prints `VALIDATION PASSED`.
- All unit tests pass with `0` errors and `0` failures.
