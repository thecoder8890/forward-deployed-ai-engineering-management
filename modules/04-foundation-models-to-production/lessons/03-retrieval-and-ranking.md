# L03 — Retrieval, Ranking & Error Attribution (Retrieval vs. Generation)

## Client Decision

When the RAG prototype gives a wrong answer on a test case, junior engineers immediately rewrite the prompt. How do you **separate retrieval errors from generation errors** so you fix the actual root cause?

## Terminology & First Principles

Every RAG failure belongs to exactly one of two buckets:
- **Retrieval Failure:** The correct policy chunk (`POL-DEMO v2 §4.2`) never appeared in the top-$k$ retrieved passages (or a superseded `v1` chunk crowded it out). *No amount of prompt engineering can fix a missing chunk!*
- **Generation / Grounding Failure:** The right chunk *was* in top-$k$, but the model ignored it, cited the wrong section, or failed to abstain when top-$k$ had low relevance.

### Two-Stage Error Attribution Diagnostic

```mermaid
flowchart TD
    ERR["Wrong Answer Observed on Eval Case"] --> Q1{"Was Expected Chunk in<br/>Top-k Retrieved Passages?"}
    Q1 -->|"No (Retrieval Miss)"| RFIX["Fix Data / Retriever Layer:<br/>1. Check as_of effective-date filter<br/>2. Fix section chunking (M03)<br/>3. Improve lexical + dense reranking"]
    Q1 -->|"Yes (Chunk Retrieved)"| Q2{"Was Expected Chunk Ranked #1<br/>or Buried Behind Distractors?"}
    Q2 -->|"Buried (e.g., EVAL-11)"| RANK["Improve Reranker / Metadata Boost"]
    Q2 -->|"Ranked #1"| GFIX["Fix Prompt / Validator Layer:<br/>1. Tighten JSON citation contract<br/>2. Enforce score threshold for abstention"]
```

## Worked Example — Baseline vs. Improved Retriever (`src/rag_pipeline.py`)

Comparing `retrieve_baseline()` vs. `retrieve_improved()` across the 24-case evaluation set (`src/eval_runner.py`):
- **`baseline` (naive keyword overlap, no `as_of` filter, no abstention floor):**
  - `recall_at_3 = 0.8889` (`16/18`), `citation_correctness = 0.6111` (`11/18`), `appropriate_abstention = 0.0` (`0/6`), superseded-policy accuracy `1/6`.
  - *Root cause:* Superseded `POL-DEMO v1` outranked `v2` on 5 of 6 date-sensitive cases, and zero-relevance queries still forced a hallucinated citation.
- **`improved` (`as_of` effective-date pre-filter + section-aware scoring + abstention threshold):**
  - `recall_at_3 = 1.0000` (`18/18`), `citation_correctness = 0.9444` (`17/18`), `appropriate_abstention = 1.0000` (`6/6`), `forbidden_violations = 0`.
  - *Single remaining miss (`EVAL-11`):* Chunk *is* in top-3 (`recall@3 = 1.0`), but an ambiguous query ranked a sibling section #1 → clearly attributed to **reranking**, not missing data!

## Where It Fails & Anti-Patterns

1. **Prompt-Tweaking a Broken Retriever:** Spending 3 days editing system prompts when `effective_from <= as_of` wasn't filtering out `POL-DEMO v1`.
2. **Evaluating End-to-End Accuracy Only:** Reporting one blended percentage hides whether you need a better chunker, reranker, or prompt.

## Hands-On Exercise

Run `python3 modules/04-foundation-models-to-production/src/eval_runner.py` and inspect `EVAL-11` in [`../deliverables/error-analysis.md`](../deliverables/error-analysis.md).
