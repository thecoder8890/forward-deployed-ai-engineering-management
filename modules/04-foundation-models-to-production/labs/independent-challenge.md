# Independent Challenge: Multi-Citation Support & Drift Simulation

## Task
1. Create a 4-case **development set** (separate from `m04_eval_set.jsonl`) containing multi-section questions (e.g., pending/settled + authority to refund).
2. Extend a copy of `analyze_case()` to emit up to 2 grounded citations when the second chunk exceeds `80%` of the top chunk's score, and test on your dev set first.
3. Simulate policy drift by removing `POL-DEMO` v2 from a temporary chunks file and verify that `eval_runner.py` immediately detects the regression in `citation_correctness`.

## Pass Criteria
- Never tune thresholds directly on the 24 held-out cases; use your separate dev set.
- Drift simulation triggers a measurable drop below the 95% rollback threshold.
