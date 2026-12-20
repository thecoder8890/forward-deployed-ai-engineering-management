# L05 — Token & Infrastructure Unit Economics

## Client Decision

Engineering wants to know how much per-case LLM token spend fits inside the INR 30,000/month recurring budget after reserving fixed infrastructure and SME maintenance costs.

## Unit Cost Breakdown

Suppose monthly recurring OpEx of INR 30,000 is partitioned as:
- Fixed container hosting + logs + index storage: INR 12,000 / mo
- Monthly SME evaluation & policy refresh allocation: INR 8,000 / mo
- Variable inference/token budget remaining: **INR 10,000 / mo**

At 6,000 adopted cases/month (`10,000 × 60%`), the maximum sustainable variable inference cost is:
$$\text{Max Variable Cost/Case} = \frac{\text{INR } 10,000}{6,000\text{ cases}} = \text{INR } 1.67/\text{case}$$

## Cost Control Levers (Java/Backend Parallels)

1. **Prompt & Chunk Budgeting:** Pass top-3 section chunks (~600 tokens) instead of dumping an entire 40-page PDF (~15,000 tokens).
2. **Tiered Model Routing:** Use a fast, low-cost model for standard `POL-DEMO` lookups and reserve a larger reasoning model only for escalated complex disputes.
3. **Deterministic Pre-Filters:** Run M03/M04 rule & status checks before invoking an LLM (saves tokens on malformed or clearly out-of-scope queries).

## Exercise

If an unoptimized multi-step agent makes 6 redundant LLM calls per case at INR 0.50/call (INR 3.00/case), calculate the monthly OpEx overrun at 6,000 adopted cases and its effect on payback.
