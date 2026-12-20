# L03: Retrieval and Ranking

**Client decision:** Your baseline keyword retriever returns `POL-DEMO` v1 (2024) on `CASE-0042` and hallucinates a match on `CASE-0043` (crypto wallet). You must build a section-aware, date-filtered retriever and separate **retrieval errors** from **generation errors**.

## Prerequisites & Glossary
- Completed [L02](./02-model-selection.md) and [Module 03 L05–L06](../../03-data-layer-engineering/lessons/05-chunking-strategies.md).

## Comparing Baseline vs. Improved Retrieval (`src/rag_pipeline.py`)
1. **Simple Lexical Baseline:** Scores raw token overlap across *all* indexed chunks (ignoring `effective_from`/`effective_to` and without a minimum relevance cutoff).
   - *Failure 1:* On superseded-policy questions (`EVAL-13`..`EVAL-18`), returns v1 instead of v2 (or vice versa) because both share identical keywords.
   - *Failure 2:* On `CASE-0043` (crypto wallet), returns a low-overlap chunk instead of abstaining.
2. **Improved Pipeline:**
   - **Pre-filter:** Strictly enforce `effective_from <= as_of` and `(effective_to is None or as_of <= effective_to)`.
   - **Section-aware weighted scoring:** Weight heading + domain terms + policy signals (`pending/settled`, `currency`, `refund/authority`, `calendar days`).
   - **Abstention threshold:** If top score falls below the calibrated threshold, return `[]` and trigger `insufficient_evidence`.

## Error Attribution Rule (Retrieval vs. Generation)
- **Retrieval failure:** The gold chunk `(policy_id, version, section)` is **not** in `top_k`. Fix chunking, metadata filters, or ranking.
- **Generation failure:** The gold chunk **is** in `top_k`, yet the draft omits the citation, cites the wrong section, or draws a forbidden conclusion (e.g., declaring a confirmed duplicate on a pending + settled pair). Fix prompt/schema/verifier.

## Independent Exercise
Run `python3 modules/04-foundation-models-to-production/src/eval_runner.py` and compare `lexical_baseline` vs. `improved_pipeline` on the `superseded` and `insufficient_evidence` groups in `deliverables/benchmark.csv`.
