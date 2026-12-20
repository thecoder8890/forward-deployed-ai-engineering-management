# Guided Lab: 30-Row Reconciliation, Idempotency & Chunk Comparison

## Inputs
- [`shared/data/m03_events.csv`](../../../shared/data/m03_events.csv) (30 rows: 24 valid unique, 3 exact dupes, 3 invalid).
- [`shared/data/policies.json`](../../../shared/data/policies.json) (`POL-DEMO` v1/v2 + `POL-TIMELINE` v1).

## Commands
```bash
python3 modules/03-data-layer-engineering/src/pipeline.py
python3 modules/03-data-layer-engineering/src/pipeline.py  # second run to verify idempotency
python3 -m unittest discover -s modules/03-data-layer-engineering/tests -p "test_*.py" -v
python3 modules/03-data-layer-engineering/src/pyspark_pipeline.py  # optional if pyspark installed
```

## Expected Results
- `deliverables/quality-report.json` shows `30 = 24 + 3 + 3` and `pii_redaction_verified: true`.
- `deliverables/chunk-comparison.csv` shows section-based chunking preserves `4 / 4` exception clauses vs. fixed-length splitting exceptions across boundaries.
- Re-running `pipeline.py` twice yields identical `chunk_id` and `content_sha256` entries in `shared/data/policy_chunks.json`.

## Troubleshooting
- If PySpark prints `SKIPPED`, Java/PySpark is optional; pure-Python parity tests still pass.
