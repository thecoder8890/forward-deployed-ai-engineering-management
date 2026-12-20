# Pipeline Runbook — Rebuilding the Policy Chunk Index

## Standard Rebuild Command (Idempotent)
```bash
python3 modules/03-data-layer-engineering/src/pipeline.py
```

## Publishing a New Policy Version (e.g., `POL-DEMO` v3)
1. Set `effective_to` on `POL-DEMO` v2 to the day before v3 takes effect and set `status: "superseded"`. **Never delete v2** so historical audits remain reproducible.
2. Append `POL-DEMO` v3 with `effective_from` and `effective_to: null`, `status: "active"`.
3. Re-run `pipeline.py` and verify `deliverables/lineage.csv` shows both v2 and v3 with distinct `chunk_id` and `content_sha256`.
4. Run Module 04's evaluation runner to confirm no regression on superseded-policy test cases.
