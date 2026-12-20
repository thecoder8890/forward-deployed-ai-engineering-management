# L06 — Embeddings, Cosine Similarity & Metadata Pre-Filtering

## Client Decision

Meridian asks: *"If we use semantic vector embeddings, why did our prototype still retrieve `POL-DEMO v1` (2025) when an analyst asked about a March 2026 dispute?"* You must understand how similarity math works and why **metadata pre-filtering** is non-negotiable.

## Terminology & First Principles

- **Embedding Vector ($\vec{v} \in \mathbb{R}^d$):** Maps text into a dense numeric vector where semantically similar passages lie at small angles to one another.
- **Cosine Similarity:** Measures directional similarity independent of document length:
  $$\cos(\theta) = \frac{\vec{a} \cdot \vec{b}}{\|\vec{a}\| \, \|\vec{b}\|}$$
  Range: `-1.0` (opposite) to `+1.0` (identical direction).
- **Why Embeddings Fail on Policy Versions:** `POL-DEMO v1 §4.2` and `POL-DEMO v2 §4.2` share ~90% of the same words, so their cosine similarity to `CASE-0042` is nearly identical (`0.91` vs `0.92`). **Never rely on vector similarity to distinguish dates, versions, or tenant IDs**—always apply deterministic **metadata pre-filtering** first!

### Hybrid Metadata Pre-Filter + Retrieval Pipeline

```mermaid
flowchart LR
    Q["Query: CASE-0042<br/>as_of = 2026-03-15<br/>tenant = RETAIL-CARDS"] --> F["1. Deterministic Pre-Filter<br/>effective_from <= as_of<br/>AND (effective_to IS NULL OR as_of <= effective_to)"]
    IDX[("All 6 Policy Chunks<br/>(v1 + v2)")] --> F
    F -->|"Only Active Chunks Pass"| SIM["2. Score Candidates<br/>(Lexical BM25 / Cosine Similarity)"]
    SIM --> TOP["3. Top-k Selection + Threshold Gate<br/>(Rank 1: POL-DEMO v2 §4.2)"]
```

## Worked Numerical Example — 2D Cosine Similarity by Hand

Suppose a simplified 2D embedding space represents `[duplicate_charge_concept, wire_fraud_concept]`:
- Query $\vec{q}$ (`CASE-0042`): `[3, 1]` $\implies \|\vec{q}\| = \sqrt{3^2 + 1^2} = \sqrt{10} \approx 3.162$
- Chunk $\vec{a}$ (`POL-DEMO v2 §4.2`): `[4, 1]` $\implies \|\vec{a}\| = \sqrt{17} \approx 4.123$
- Chunk $\vec{b}$ (Wire Fraud): `[0, 5]` $\implies \|\vec{b}\| = 5.000$

Compute similarities:
- $\cos(\vec{q}, \vec{a}) = \frac{3(4) + 1(1)}{3.162 \times 4.123} = \frac{13}{13.038} \approx \mathbf{0.997}$ (strong match)
- $\cos(\vec{q}, \vec{b}) = \frac{3(0) + 1(5)}{3.162 \times 5.000} = \frac{5}{15.811} \approx \mathbf{0.316}$ (below threshold → reject)

## Where It Fails & Anti-Patterns

1. **Post-Filtering Instead of Pre-Filtering:** Fetching top-3 globally and *then* filtering out superseded `v1` chunks can leave you with 0 results when `v1` crowded out `v2`.
2. **Ignoring Hybrid Lexical + Dense Signals:** Pure dense embeddings often miss exact policy codes (`POL-DEMO`, `§4.2`, `TX-100`); combining metadata filtering + lexical/BM25 + dense embeddings yields far stronger precision in banking.

## Hands-On Exercise

Read [`../deliverables/pipeline-runbook.md`](../deliverables/pipeline-runbook.md) and trace how `shared/data/policy_chunks.json` feeds directly into Module 04's `retrieve_improved()` function.
