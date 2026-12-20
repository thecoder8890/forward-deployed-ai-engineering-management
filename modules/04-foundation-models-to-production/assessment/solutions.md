# Module 04 Assessment Solutions, Rubric & Remediation Map

## Part A: Multiple Choice Answers (8 Points)
1. **B** — `temperature=0` reduces randomness, not ungrounded fabrication.
2. **B** — `(1/2 + 1/1 + 0/3) / 3 = 1.5 / 3 = 0.50`.
3. **A** — `(1 + 1 + 0) / (2 + 1 + 3) = 2/6 ≈ 0.3333`.
4. **B** — Zero relevant chunks makes recall undefined; measure abstention separately.
5. **A** — Citation existence ≠ entailment/support; forbidden claims must be checked separately.
6. **B** — Fail closed: never forward unvalidated text into the CRM.
7. **B** — Keep a separate development set so held-out metrics stay honest.
8. **A** — Unchanged held-out score + rising live abstentions points directly to input-mix shift.

## Part B: Scenario Model Answers (12 Points)
- **S1 (4 pts):** Retrieving wider/noisier top-k context can include conflicting or superseded passages that confuse the generator, causing confident but unsupported synthesis unless date filtering and citation-claim checks are enforced.
- **S2 (4 pts):** Both pass the ≥95% citation gate; Model B meets latency SLOs at ~3.3× lower inference cost, making it the primary pilot model while reserving Model A for escalated complex cases (documented in `model-card.md`).
- **S3 (4 pts):** Check (1) `lineage.csv` `effective_from` & `content_sha256` vs. Policy Repo (stale index?), (2) ETL ingestion job logs/freshness alert, (3) trigger idempotent re-index (`pipeline.py`), and (4) re-run held-out evaluation.

## Part C: Practical Task Rubric (20 Points)
- **Reproducible Benchmark Execution (6 pts):** `eval_runner.py` runs cleanly; `benchmark.csv` shows baseline vs. improved across all metrics.
- **Denominator & Math Accuracy (5 pts):** Macro vs. pooled recall verified; no-evidence cases excluded from recall.
- **Failure Attribution (5 pts):** Clearly separates retrieval failures (date filter/abstention) from ranking/generation issues.
- **Tests Passing (4 pts):** All 5 unit tests in `tests/test_rag.py` pass.

## Remediation Map
- Q1, Q6 → [L01](../lessons/01-foundation-models.md), [L04](../lessons/04-production-prompts.md)
- S2 → [L02](../lessons/02-model-selection.md)
- Q2–Q5, Q7, S1 → [L03](../lessons/03-retrieval-and-ranking.md), [L05](../lessons/05-evaluation-metrics.md)
- Q8, S3 → [L06](../lessons/06-drift-and-quality.md)
