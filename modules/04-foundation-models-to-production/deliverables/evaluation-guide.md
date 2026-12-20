# Evaluation Guide — RAG Quality & Denominator Definitions

## Metric Definitions (24-Case Held-Out Set)
- **Retrieval Recall@3** (`denominator = 18` answerable cases; excludes 6 `insufficient_evidence` cases): Fraction of answerable cases where the gold `(policy_id, version, section)` appears in top-3 retrieved chunks.
- **Citation Correctness** (`denominator = 18` answerable cases): Fraction of answerable cases where the top cited `(policy_id, version, section)` exactly matches the expected active/historical policy version.
- **Appropriate Abstention** (`denominator = 6` no-evidence cases): Fraction of out-of-scope cases returning `status: "insufficient_evidence"` and `citations: []`.
- **Forbidden Conclusion Violations** (`denominator = 24`): Count of drafts containing disallowed conclusions (e.g., `"confirmed duplicate"` on pending+settled pairs or `"issue refund"`).

## Worked Hand Check (Macro vs. Pooled Recall@3)
For three questions with 2, 1, and 3 relevant chunks retrieving 1, 1, and 0 relevant chunks:
- **Macro Recall@3:** `(1/2 + 1/1 + 0/3) / 3 = 0.50`
- **Pooled Recall@3:** `(1 + 1 + 0) / (2 + 1 + 3) = 2/6 ≈ 0.3333`

## Measured vs. Estimated Results
- **Measured (offline deterministic runner):** `recall_at_3`, `citation_correctness`, `appropriate_abstention`, `p95_latency_ms` (`< 0.1 ms` local retrieval).
- **Estimated (live VPC LLM):** `est_live_cost_inr_per_req = INR 0.35` (~525 input + ~120 output tokens at illustrative private-endpoint rates) and ~1,100 ms live generation latency.
