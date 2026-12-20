# L05: Evaluation Metrics

**Client decision:** Compliance requires proof of RAG quality before pilot sign-off. You must run a 24-case held-out evaluation set (6 straightforward, 6 ambiguous, 6 superseded policy, 6 insufficient evidence) and define every denominator explicitly so nobody confuses macro recall with pooled recall.

## Prerequisites & Glossary
- Completed [L04](./04-production-prompts.md).
- Inspect [`shared/data/m04_eval_set.jsonl`](../../../shared/data/m04_eval_set.jsonl).

## Worked Hand Calculation: Macro Recall@3 vs. Pooled Recall@3
Suppose 3 answerable questions have **2**, **1**, and **3** relevant chunks respectively, and top-3 retrieval recovers **1**, **1**, and **0** relevant chunks:
- **Per-question recalls:** $r_1 = \frac{1}{2} = 0.50$, $r_2 = \frac{1}{1} = 1.00$, $r_3 = \frac{0}{3} = 0.00$.
- **Macro Recall@3** (equal weight per question):
  $$\text{Macro Recall@3} = \frac{\frac{1}{2} + \frac{1}{1} + \frac{0}{3}}{3} = \frac{1.50}{3} = \mathbf{0.50}$$
- **Pooled (Micro) Recall@3** (weighted by total relevant chunks):
  $$\text{Pooled Recall@3} = \frac{1 + 1 + 0}{2 + 1 + 3} = \frac{2}{6} \approx \mathbf{0.3333}$$

**Critical Denominator Rule:** **Exclude no-evidence (`insufficient_evidence`) cases from Recall@k** because their relevant-chunk denominator is `0`. Evaluate no-evidence cases separately via **Appropriate Abstention Rate** (`correct abstentions / 6`).

## Why a Valid Document ID Alone Does Not Prove Support
A draft can cite `POL-DEMO` v2 s4.2 (a real, active chunk!) and still conclude *"Customer was charged twice; issue refund"*—which directly contradicts section 4.2! True **Answer Support** requires both (1) a valid retrieved citation AND (2) zero forbidden/contradicted claims.

## Review Question
*How could retrieval recall@3 improve while the number of unsupported answers increases?*  
**Answer:** Retrieving more passages (or noisier long chunks) can introduce conflicting rules or distract the generator into over-confident synthesis when no abstention or citation-claim check is enforced.
