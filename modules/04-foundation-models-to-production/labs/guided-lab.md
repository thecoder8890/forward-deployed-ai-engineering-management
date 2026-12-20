# Guided Lab: Reproducible 24-Case RAG Benchmark & Failure Inspection

## Commands
```bash
python3 modules/04-foundation-models-to-production/src/eval_runner.py
python3 -m unittest discover -s modules/04-foundation-models-to-production/tests -p "test_*.py" -v
```

## Steps
1. Inspect `deliverables/benchmark.csv` and verify how `improved` lifts `citation_correctness` from `0.6111` to `0.9444` and `appropriate_abstention` from `0.0` to `1.0`.
2. Inspect `deliverables/error-analysis.md` to verify why `EVAL-11` is a top-1 ranking trade-off (both `4.2` and `5.1` were in top-3) rather than a retrieval miss.
3. Verify `CASE-0042` and `CASE-0043` outputs against the Cross-Module Example Contract.

## Pass Criteria
- All 5 tests in `tests/test_rag.py` pass.
- You can explain the difference between retrieval recall@3 and answer support without tuning on held-out cases.
