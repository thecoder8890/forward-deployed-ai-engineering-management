# Module 03 Assessment Solutions, Rubric & Remediation Map

## Part A: Multiple Choice Answers (8 Points)
1. **B** — Aggregating child rows prevents 1-to-many join fan-out.
2. **A** — Single deterministic categorization preserves `input = accepted + duplicates + rejected`.
3. **C** — `dropDuplicates` requires a wide shuffle by key; `filter/select/withColumn` are narrow.
4. **B** — Single-node Python avoids JVM/cluster overhead on small-to-medium datasets.
5. **B** — Fixed windows slice exception clauses away from their governing rule.
6. **C** — $(1)(0) + (0)(1) = 0$; zero overlap signals abstention territory.
7. **B** — Retaining superseded versions with closed `effective_to` preserves audit reproducibility.
8. **B** — Fix the chunker first; prompting cannot invent an exception that never reached the context window.

## Part B: Scenario Model Answers (12 Points)
- **S1 (4 pts):** Deterministic business keys (`event_id` for events, `{policy_id}-v{version}-s{section}-c0` + `content_sha256` for chunks) make ingestion idempotent; replayed rows are counted as duplicates without mutating accepted outputs.
- **S2 (4 pts):** Prompt-level hiding is probabilistic and leaves raw PHI stored inside the vector DB (compliance breach). De-identification must happen deterministically in the upstream ETL layer before indexing.
- **S3 (4 pts):** Classic **data skew** on the `merchant` partition key. Mitigate with Adaptive Query Execution (AQE skew join optimization) or key salting (`merchant + "_" + rand(0..N)` followed by two-stage aggregation).

## Part C: Practical Task Rubric (20 Points)

| Criterion | Full Credit | Partial Credit | Zero Credit |
|---|---|---|---|
| **Reconciliation (6 pts)** | Exact `30 = 24 + 3 + 3` with single quarantine reason per bad row | Totals match but missing reasons | Unreconciled counts |
| **Idempotency & Redaction (6 pts)** | Zero duplicate chunks on double run; 100% email redaction | One of two verified | Duplicates or raw email leaked |
| **Chunking Comparison (4 pts)** | Quantitative table comparing fixed vs. section chunking & exception preservation | Qualitative description only | Missing comparison |
| **Version Retention & Tests (4 pts)** | v1 and v2 retained with `effective_from`/`to`; all 3 unit tests pass | Partial tests | Tests fail |

## Remediation Map
- Q1, Q2, S1 → [L01](../lessons/01-data-sources-and-contracts.md), [L02](../lessons/02-python-etl-and-elt.md)
- Q3, Q4, S3 → [L03](../lessons/03-pyspark-pipelines.md)
- Q7, S2 → [L04](../lessons/04-quality-and-lineage.md), [case-study.md](../case-study.md)
- Q5, Q6, Q8 → [L05](../lessons/05-chunking-strategies.md), [L06](../lessons/06-embeddings-and-retrieval.md)
