# L02 — Python ETL vs. ELT Pipelines & Deterministic Reconciliation

## Client Decision

Meridian's Data Steward asks: *"How do I know your ingestion script didn't silently drop 5 dispute events or leak customer emails into the AI index?"* You must choose between **ETL** and **ELT** and prove exact row reconciliation.

## Terminology & First Principles

- **ETL (Extract → Transform → Load):** Redact PII, validate schemas, and quarantine malformed rows *before* loading into the AI store. Mandatory when raw PII (`customer_email`, `card_pan`) is legally barred from landing in the downstream analytics/AI zone (e.g., **Healthcare HIPAA de-identification** before clinical NLP, or **Meridian India DPDP** redaction before AI indexing).
- **ELT (Extract → Load → Transform):** Land raw immutable files in a locked bronze/raw lakehouse first, then transform with SQL/Spark into silver/gold tables. Ideal when raw data is already permitted inside the warehouse boundary and replayability is paramount.
- **Exact Reconciliation Invariant:** Every batch run must satisfy:
  $$\text{Input Rows} = \text{Accepted Rows} + \text{Duplicate Rows} + \text{Quarantined (Rejected) Rows}$$

### Deterministic ETL & Quarantine Pipeline (`src/pipeline.py`)

```mermaid
flowchart LR
    IN["Raw Input<br/>(m03_events.csv: 30 rows)"] --> VAL{"1. Schema & Enum Check<br/>(BEFORE Deduplication)"}
    VAL -->|"Invalid (3 rows)"| Q["Quarantine Log<br/>EVT-BAD-1: negative_amount_minor<br/>EVT-BAD-2: invalid_state:unknown_state<br/>EVT-BAD-3: missing_case_id"]
    VAL -->|"Valid (27 rows)"| DEDUP{"2. Dedup by event_id"}
    DEDUP -->|"Duplicate (3 rows)"| DUP["Duplicate Counter<br/>(3 exact dupes skipped)"]
    DEDUP -->|"Unique (24 rows)"| RED["3. PII Redaction<br/>(customer_email -> [REDACTED_EMAIL])"]
    RED --> OUT["Clean Silver Output<br/>(24 accepted rows)<br/>Check: 30 = 24 + 3 + 3"]
```

## Worked Example — Verified `src/pipeline.py` Run

- **Input:** `shared/data/m03_events.csv` (`30` total rows).
- **Step 1 (Validate First):** Checking schema *before* deduplication ensures a malformed row never gets double-counted as both invalid and duplicate. Catches exactly `3` rows (`EVT-BAD-1`, `EVT-BAD-2`, `EVT-BAD-3`).
- **Step 2 (Deduplicate):** `seen_event_ids` filters `3` exact duplicate `event_id` rows.
- **Step 3 (Redact & Verify):** All `24` accepted rows have `customer_email == "[REDACTED_EMAIL]"` (`pii_redaction_verified: true`).
- **Output (`deliverables/quality-report.json`):** `"formula_check": "30 = 24 + 3 + 3"`.

## Mini-Case — Healthcare De-Identification (ETL Mandatory)

In a hospital clinical-notes RAG project, raw discharge summaries contain patient names, MRNs, and dates of birth (PHI). Running **ETL** de-identification *before* embedding ensures PHI never enters the vector database or external embedding API.

## Where It Fails & Anti-Patterns

1. **Deduplicating Before Validation:** If the first occurrence of `event_id` is malformed and the second is valid, naive dedup-first drops the good row.
2. **Non-Idempotent Appends:** Re-running a pipeline on unchanged data appends 6 duplicate chunks every night unless keyed deterministically (`chunk_id`).

## Hands-On Exercise

Run `python3 modules/03-data-layer-engineering/src/pipeline.py` twice in a row and verify `shared/data/policy_chunks.json` still contains exactly `6` chunks with identical SHA-256 hashes.
