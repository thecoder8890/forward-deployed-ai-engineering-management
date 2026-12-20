# Error Analysis — 24-Case Held-Out Evaluation

## Measured Results (`deliverables/benchmark.csv`)

| Pipeline | Recall@3 (n=18) | Citation Correctness (n=18) | Appropriate Abstention (n=6) | Superseded Group (n=6) | Ambiguous Group (n=6) |
|---|---:|---:|---:|---:|---:|
| `baseline` | 0.8889 (16/18) | 0.6111 (11/18) | 0.0000 (0/6) | 1/6 | 4/6 |
| `improved` | **1.0000 (18/18)** | **0.9444 (17/18)** | **1.0000 (6/6)** | **6/6** | **5/6** |

## Failure Attribution
1. **Baseline failures on `superseded` (5/6 failed):** Pure retrieval failure—omitting the `as_of` effective-date filter allowed `POL-DEMO` v1 and v2 to tie on lexical overlap. Fixed completely (`6/6`) by deterministic metadata filtering.
2. **Baseline failures on `insufficient_evidence` (6/6 failed):** Retrieval returned low-overlap policy chunks instead of abstaining. Fixed (`6/6`) by adding out-of-scope guard + minimum relevance threshold.
3. **Remaining `improved` miss on 1 `ambiguous` case (`EVAL-11`):** Question mentions both `"pending and settled"` (`4.2`) and `"credit the account"` (`5.1`). Recall@3 retrieved *both* `4.2` and `5.1` (`100%` recall), but rank-1 picked `4.2` while gold expected `5.1`. **Remediation:** In multi-section queries, return top-2 verified citations when both exceed threshold rather than truncating to 1 citation—without tuning on the held-out set directly.
