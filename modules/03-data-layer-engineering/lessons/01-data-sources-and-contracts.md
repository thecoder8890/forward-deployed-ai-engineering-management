# L01: Data Sources and Contracts

**Client decision:** Meridian's analytics team joined `dispute_cases` directly to `transactions` and `policies` in SQL—and accidentally doubled the reported disputed INR total for `CASE-0042` because two transactions matched one case. You must establish data contracts, business keys, event vs. processing time, and fan-out-safe joins.

## Prerequisites & Glossary
- Familiar with SQL joins and primary keys (see [Bridge](../../../preparation/python-and-sql/python-for-java-developers.md)).

## Core Concepts
- **Business Key vs. Surrogate Key:** `case_id` (`CASE-0042`) and `event_id` (`EVT-001`) are stable business keys; never use auto-incrementing row IDs for cross-system idempotency.
- **Event Time vs. Processing Time:** `event_time` (`2026-03-14T10:05:00Z`) is when the card transaction happened; `processing_time` is when ETL ingested it. Policy eligibility (`as_of`) must always use **event/case time**, never late ingestion time.
- **Schema Evolution:** Additive optional columns are backward-compatible; renaming `amount_minor` or changing integer minor units to floats is a breaking change requiring a new contract version (`v2`).

## Worked Example: Preventing Join Fan-Out
Suppose `cases` has 1 row for `CASE-0042` (`case_fee_minor = 50000`), and `transactions` has 2 rows (`TX-100`, `TX-101`).
- **Broken join:** `SELECT SUM(c.case_fee_minor) FROM cases c JOIN transactions t ON c.case_id = t.case_id;` returns `100000` (2× fan-out!).
- **Safe join (aggregate child first):**
  ```sql
  WITH tx_agg AS (
    SELECT case_id, COUNT(*) AS tx_count, SUM(amount_minor) AS total_tx_minor
    FROM transactions
    GROUP BY case_id
  )
  SELECT c.case_id, c.case_fee_minor, t.tx_count, t.total_tx_minor
  FROM cases c
  LEFT JOIN tx_agg t ON c.case_id = t.case_id;
  ```
  Returns exactly 1 row for `CASE-0042`: `case_fee_minor = 50000`, `tx_count = 2`, `total_tx_minor = 250000`.

## Independent Exercise
Why must a join between `cases` and `policies` filter on `case.as_of >= p.effective_from AND (p.effective_to IS NULL OR case.as_of <= p.effective_to)`? Check [deliverables/data-dictionary.md](../deliverables/data-dictionary.md).
