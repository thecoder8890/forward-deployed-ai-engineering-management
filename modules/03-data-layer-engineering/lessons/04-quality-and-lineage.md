# L04 — Data Quality, Quarantine, Idempotency & Lineage

## Client Decision

Six months after launch, a bank regulator asks: *"On March 15, 2026, why did your assistant tell Analyst #14 to cite `POL-DEMO v2 §4.2` for `CASE-0042`? Prove which exact file, byte hash, and pipeline version generated that passage."*

## Terminology & First Principles

- **Content Fingerprinting (SHA-256):** Hashing each normalized chunk (`sha256_text(full_text)[:16]`) detects silent text edits even if someone forgot to bump the document version number.
- **Temporal Version Retention (SCD Type 2):** Never overwrite `POL-DEMO v1` when `v2` arrives. Keep both with `effective_from`, `effective_to`, and `status` (`superseded` vs `active`) so historical audits on `2025-11-10` still retrieve `v1`.
- **Idempotency:** Running the ingestion job $N$ times on unchanged inputs produces the exact same `chunk_id` set, row counts, and SHA-256 hashes—zero duplicate chunks.

*Java / Spring Boot Parallel:* Equivalent to Flyway/Liquibase immutable migrations combined with Hibernate Envers / SCD Type 2 audit tables.

### End-to-End Chunk Lineage & Idempotent Upsert Flow

```mermaid
flowchart TD
    SRC["Source Policy File<br/>(shared/data/policies.json)"] --> VER["Retain Both Versions<br/>(POL-DEMO v1: superseded<br/>POL-DEMO v2: active)"]
    VER --> KEY["Deterministic Key:<br/>chunk_id = policy_id-v{ver}-s{sec}-c0"]
    KEY --> HASH["Compute Fingerprint:<br/>content_sha256 + transform_version"]
    HASH --> UPSERT{"Already in Index with<br/>Same SHA-256?"}
    UPSERT -->|"Yes (Re-run)"| NOOP["Idempotent No-Op<br/>(0 Duplicate Chunks)"]
    UPSERT -->|"No (New / Updated)"| WRITE["Write to policy_chunks.json<br/>+ Append deliverables/lineage.csv"]
```

## Worked Example — Tracing `POL-DEMO-v2-s4.2-c0` in `deliverables/lineage.csv`

Every row in `deliverables/lineage.csv` captures 10 audit columns:
- `chunk_id`: `POL-DEMO-v2-s4.2-c0`
- `policy_id`: `POL-DEMO`, `version`: `2`, `section`: `4.2`
- `effective_from`: `2026-01-01`, `effective_to`: `null`, `status`: `active`
- `source_file`: `shared/data/policies.json`, `transform_version`: `m03-etl-v1.0.0`, `content_sha256`: 16-char SHA-256 prefix

If `test_pipeline.py` runs `run_pipeline()` twice back-to-back, `chunks_run_1 == chunks_run_2` holds byte-for-byte.

## Where It Fails & Anti-Patterns

1. **Random UUIDs as Chunk IDs:** Generating `uuid4()` on every ingestion run makes idempotent upserts impossible and silently doubles the vector index on every retry.
2. **Dropping Superseded Policies:** Deleting `v1` breaks auditability for historical disputes opened before `2026-01-01`.

## Hands-On Exercise

Run `python3 -m unittest discover -s modules/03-data-layer-engineering/tests -p "test_*.py" -v` and inspect `test_historical_policy_version_retained` and `test_idempotent_rerun_produces_identical_chunks`.
