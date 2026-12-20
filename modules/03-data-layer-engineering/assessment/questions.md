# Module 03 Assessment (40 Points)

- **Part A — Multiple Choice:** 8 questions × 1 pt = **8 points**
- **Part B — Scenario Analysis:** 3 questions × 4 pts = **12 points**
- **Part C — Practical Task:** 1 deliverable = **20 points**

## Part A: Multiple Choice (8 Points)
1. **Q1 (1 pt):** Why should child transaction rows be aggregated before joining to parent case fees?
   - A) SQL forbids `LEFT JOIN`.
   - B) To prevent 1-to-many join fan-out from multiplying parent-level sums.
   - C) To increase shuffle size.
   - D) To convert integers to floats.
2. **Q2 (1 pt):** In `m03_events.csv`, why are validation checks executed *before* deduplication?
   - A) So malformed rows receive one deterministic quarantine reason rather than being double-counted across categories.
   - B) Because Python dicts cannot hold invalid strings.
   - C) To make `accepted + duplicates + rejected` exceed 30.
   - D) To speed up cosine similarity.
3. **Q3 (1 pt):** Which PySpark operation triggers a wide shuffle across partitions?
   - A) `.filter()`
   - B) `.select()`
   - C) `.dropDuplicates(["event_id"])`
   - D) `.withColumn()`
4. **Q4 (1 pt):** When is local Python/SQLite preferable to Apache Spark?
   - A) Multi-terabyte lakehouse joins.
   - B) Small-to-medium datasets (e.g., 30 to 500K rows) where JVM startup and cluster ops outweigh distributed benefits.
   - C) Streaming 1M events/sec.
   - D) Never.
5. **Q5 (1 pt):** What is the primary risk of fixed-length character chunking on banking policies?
   - A) It creates too few chunks.
   - B) It splits policy exceptions from their parent rule across chunk boundaries.
   - C) It deletes `effective_from` dates.
   - D) It requires a GPU.
6. **Q6 (1 pt):** What is the cosine similarity between orthogonal 2D vectors $\mathbf{a} = [1, 0]$ and $\mathbf{b} = [0, 1]$?
   - A) `1.0`
   - B) `0.5`
   - C) `0.0`
   - D) `-1.0`
7. **Q7 (1 pt):** When `POL-DEMO` v2 is published on `2026-01-01`, what should happen to v1 in the chunk index?
   - A) Delete v1 immediately.
   - B) Retain v1 with `effective_to: "2025-12-31"` and `status: "superseded"` so historical audits remain reproducible.
   - C) Overwrite v1's text with v2's text.
   - D) Remove `effective_from` from both.
8. **Q8 (1 pt):** If the right policy passage exists in the corpus but its exception is missing from retrieved context, what should change first?
   - A) Increase LLM temperature.
   - B) The chunking strategy (switch from fixed-length to section-aware chunking).
   - C) Add more system prompt adjectives.
   - D) Switch from REST to GraphQL.

## Part B: Scenario Questions (12 Points)
- **S1 (4 pts):** A Kafka producer replays yesterday's 30-event batch twice. Explain how your pipeline guarantees zero duplicate chunks and exact row reconciliation.
- **S2 (4 pts):** A hospital asks to index raw discharge PDFs directly into a cloud vector DB and "ask the LLM to hide patient names in its answer." Explain why this fails and where redaction belongs.
- **S3 (4 pts):** One merchant generates 85% of all dispute rows in a Spark `groupBy("merchant")` job, causing 19 of 20 executors to finish in 2 seconds while 1 executor runs for 18 minutes. Diagnose the issue and name two mitigations.

## Part C: Practical Task (20 Points)
Run `modules/03-data-layer-engineering/src/pipeline.py` twice, verify `30 = 24 + 3 + 3` in `quality-report.json`, inspect `chunk-comparison.csv` and `lineage.csv`, and confirm all 3 tests in `tests/test_pipeline.py` pass.
