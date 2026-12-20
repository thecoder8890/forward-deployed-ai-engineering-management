# L04: Quality and Lineage

**Client decision:** Six months after launch, a banking auditor asks: *"On `CASE-0042`, prove which exact source file, policy version, and ETL code produced the chunk cited by the assistant—and show what happened to rejected rows."* You must implement quarantine logging, content fingerprints, and end-to-end lineage.

## Prerequisites & Glossary
- Completed [L02](./02-python-etl-and-elt.md) and [L03](./03-pyspark-pipelines.md).

## Four Data Quality Dimensions
1. **Uniqueness:** One canonical record per `event_id`; duplicates counted and logged, not silently overwritten.
2. **Completeness (Required Values):** `case_id`, `event_id`, `merchant`, `currency` must be non-empty.
3. **Domain Validity (Allowed States):** `state ∈ {pending, settled, reversed}` and `amount_minor >= 0`.
4. **Referential & Temporal Integrity:** Policy chunks retain `effective_from`, `effective_to`, and `status` (`active` vs. `superseded`) so historical queries (`as_of: 2025-08-10`) still retrieve `POL-DEMO` v1.

## Lineage & Content Fingerprints
Every processed policy chunk and event record stores:
- `source_file` (e.g., `shared/data/policies.json`)
- `source_id` (`POL-DEMO:v2:4.2`)
- `transform_version` (`m03-etl-v1.0.0`)
- `effective_from` (`2026-01-01`)
- `content_sha256` (deterministic SHA-256 hash of normalized text)

**Idempotency guarantee:** Re-running `src/pipeline.py` twice hashes the exact same content into the exact same `chunk_id` (`POL-DEMO-v2-s4.2-c0`) and writes zero duplicate chunks.

## Worked Inspection
Open [`deliverables/quality-report.json`](../deliverables/quality-report.json) and [`deliverables/lineage.csv`](../deliverables/lineage.csv) after running `src/pipeline.py`. Confirm each of the 3 quarantined rows (`EVT-BAD-1`, `EVT-BAD-2`, `EVT-BAD-3`) has a single explicit `quarantine_reason`.

## Independent Exercise
Suppose `POL-DEMO` v3 is published on `2026-07-01`. What must happen to `POL-DEMO` v2's `effective_to` field in the lineage store so March 2026 audits still reproduce v2? Check [deliverables/pipeline-runbook.md](../deliverables/pipeline-runbook.md).
