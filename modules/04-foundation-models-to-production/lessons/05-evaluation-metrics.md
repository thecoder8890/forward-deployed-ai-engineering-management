# L05 — RAG Evaluation Metrics: Recall@k, Citation Correctness & Abstention

## Client Decision

Before advancing past Gate 2 (Module 07), Meridian's Risk team demands an objective, reproducible scorecard proving the assistant is accurate on answerable disputes, safe on outdated policies, and honest when no policy exists.

## Terminology & First Principles

A credible enterprise RAG evaluation suite splits test cases into **four balanced cohorts** (`shared/data/m04_eval_set.jsonl`, 24 cases = 6 per cohort):
1. **Answerable (6 cases):** Straightforward active-policy disputes (`CASE-0042` pattern).
2. **Ambiguous (6 cases):** Overlapping phrasing or multi-condition disputes (includes `EVAL-11`).
3. **Outdated / Date-Sensitive (6 cases):** Queries testing `POL-DEMO v1` vs. `v2` boundary (`as_of`).
4. **Unsupported / No-Evidence (6 cases):** Missing policy (`CASE-0043` pattern) where the **only** right answer is abstention.

### Evaluation Metric Denominator Separation

```mermaid
flowchart TB
    SET["24-Case Evaluation Set<br/>(m04_eval_set.jsonl)"] --> ANS["18 Answerable Cases<br/>(6 Direct + 6 Ambiguous + 6 Outdated)"]
    SET --> NOEV["6 Unsupported Cases<br/>(No Active Policy Exists)"]
    ANS --> M1["Recall@3 = 18/18 = 1.0000<br/>Citation Correctness = 17/18 = 0.9444"]
    NOEV --> M2["Appropriate Abstention = 6/6 = 1.0000<br/>(Must NOT dilute Recall@3 denominator!)"]
    SET --> M3["Forbidden Violations = 0 / 24<br/>p95 Latency = 0.085 ms (local)"]
```

## Formulas & Worked Example — Macro vs. Pooled Recall (`compute_macro_and_pooled_recall`)

**Critical Denominator Rule:** Never include the 6 no-evidence cases (`total_relevant = 0`) in the Recall@k denominator—dividing `0/0` is undefined!

Suppose 3 answerable queries have `(retrieved_relevant, total_relevant)` = `(1, 1)`, `(1, 2)`, `(2, 2)`:
- **Macro-Average Recall** (equal weight per query):
  $$\text{Recall}_{\text{macro}} = \frac{1/1 + 1/2 + 2/2}{3} = \frac{2.5}{3} = \mathbf{0.8333}$$
- **Pooled (Micro) Recall** (equal weight per relevant chunk):
  $$\text{Recall}_{\text{pooled}} = \frac{1 + 1 + 2}{1 + 2 + 2} = \frac{4}{5} = \mathbf{0.8000}$$

Both formulas are verified in `src/eval_runner.py` (`test_worked_macro_vs_pooled_recall`).

## Measured Benchmark Results (`deliverables/benchmark.csv`)

| Pipeline | Recall@3 (`n=18`) | Citation Correctness (`n=18`) | Appropriate Abstention (`n=6`) | Forbidden Violations (`n=24`) | Local p95 Latency |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`baseline`** | `0.8889` | `0.6111` | `0.0000` | `0` | `0.092 ms` |
| **`improved`** | **`1.0000`** | **`0.9444`** | **`1.0000`** | **`0`** | **`0.085 ms`** |

## Where It Fails & Anti-Patterns

1. **Testing Only on Happy-Path Cases:** Hides a `0%` abstention rate until a real analyst gets a fabricated policy citation in production.
2. **Leaking Eval Cases into Prompt Examples:** Hardcoding `EVAL-01` verbatim inside the system prompt inflates offline scores while failing on live traffic.

## Hands-On Exercise

Read [`../deliverables/evaluation-guide.md`](../deliverables/evaluation-guide.md) and run `python3 modules/04-foundation-models-to-production/src/eval_runner.py` to verify all four cohort scores.
