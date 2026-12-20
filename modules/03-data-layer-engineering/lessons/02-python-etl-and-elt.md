# L02: Python ETL and ELT

**Client decision:** Meridian's daily dispute export (`shared/data/m03_events.csv`) contains 30 rows—including customer emails that must be redacted before downstream AI use, 3 exact duplicate rows from a Kafka retry, and 3 malformed rows. You must build an idempotent Python ETL pipeline that preserves raw fixtures and reconciles every row.

## Prerequisites & Glossary
- Completed [L01](./01-data-sources-and-contracts.md).

## ETL vs. ELT in Enterprise Deployments
- **ETL (Extract-Transform-Load):** Clean, redact PII, and validate *before* loading into the downstream store. Essential for regulated banking when raw emails/PANs cannot enter the AI index.
- **ELT (Extract-Load-Transform):** Land raw files in a secure bronze zone (e.g., S3/Delta Lake with strict IAM) and transform into silver/gold tables using SQL or Spark.

## Same Business Rule in SQL vs. Python
**Rule:** Accept only rows with non-empty `case_id`, `amount_minor >= 0`, and `state IN ('pending', 'settled', 'reversed')`, keeping the first occurrence of each `event_id`.

- **SQL:**
  ```sql
  SELECT DISTINCT event_id, case_id, merchant, amount_minor, currency, state, event_time
  FROM raw_events
  WHERE case_id IS NOT NULL AND case_id <> ''
    AND amount_minor >= 0
    AND state IN ('pending', 'settled', 'reversed');
  ```
- **Python (`src/pipeline.py`):** Evaluates validation rules in a deterministic order (**invalid checks first, then duplicate check**) so no single row ever receives two failure categories, guaranteeing `input_count == accepted + duplicates + rejected`.

## Worked Verification (`m03_events.csv`)
Run from repo root:
```bash
python3 modules/03-data-layer-engineering/src/pipeline.py
```
Expected reconciliation: `30 input = 24 accepted + 3 duplicates + 3 rejected` (`EVT-BAD-1` negative amount, `EVT-BAD-2` unknown state, `EVT-BAD-3` missing `case_id`), with all `customer_email` values replaced by `[REDACTED_EMAIL]`.

## Independent Exercise
Inspect `modules/03-data-layer-engineering/src/pipeline.py` and explain why checking *validity before deduplication* prevents a malformed row that appears twice from distorting the duplicate count.
