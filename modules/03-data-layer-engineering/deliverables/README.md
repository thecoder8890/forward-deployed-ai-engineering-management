# Module 03 Deliverables Guide & Acceptance Checklist

## Required Reference Artifacts
1. [data-dictionary.md](./data-dictionary.md) — Schema, types, allowed states, and temporal join rules.
2. [quality-report.json](./quality-report.json) — Reconciled counts (`30 = 24 + 3 + 3`), quarantine reasons, and PII redaction check.
3. [lineage.csv](./lineage.csv) — Policy chunk IDs, versions, effective dates, transform versions, and SHA-256 fingerprints.
4. [chunk-comparison.csv](./chunk-comparison.csv) — Quantitative fixed-length vs. section-based chunking benchmark.
5. [pipeline-runbook.md](./pipeline-runbook.md) — Reproducible index rebuild and policy version update procedure.

## Acceptance Checklist
- [ ] `python3 modules/03-data-layer-engineering/src/pipeline.py` reconciles `30 = 24 + 3 + 3`.
- [ ] `python3 -m unittest discover -s modules/03-data-layer-engineering/tests -p "test_*.py" -v` passes.
- [ ] Re-running ingestion twice produces zero duplicate chunks in `shared/data/policy_chunks.json`.
- [ ] Historical `POL-DEMO` v1 remains queryable for 2025 dates while active v2 serves 2026 queries.

## Downstream Consumer
- `shared/data/policy_chunks.json` feeds [Module 04: Foundation Models to Production](../../04-foundation-models-to-production/README.md).
