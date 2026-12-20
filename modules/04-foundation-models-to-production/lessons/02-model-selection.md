# L02 — Foundation Model Selection & Multi-Criteria Benchmarking

## Client Decision

Meridian can choose among (1) a frontier cloud LLM, (2) a smaller fast cloud model, (3) a self-hosted open-weights model, or (4) a deterministic local baseline for offline testing. How do you select a model objectively rather than chasing leaderboard hype?

## Terminology & First Principles

Public leaderboards (MMLU, Arena) measure general trivia, **not** your bank's citation fidelity or abstention discipline. Select models on five enterprise axes:
1. **Task Accuracy on Your Held-Out Set:** Citation correctness and appropriate abstention on M04's 24-case dataset.
2. **Latency (p95):** Must fit inside the analyst's 3.0s interactive SLO.
3. **Unit Economics:** Cost per 1,000 requests vs. Module 08's `INR 10,000/mo` inference cap.
4. **Data Residency & Privacy:** Zero training on bank prompts, regional hosting (India DPDP).
5. **Operational Simplicity:** Managed API vs. self-hosted GPU cluster maintenance.

### Model Selection & Tiered Routing Architecture

```mermaid
flowchart TD
    REQ["Incoming Dispute Request<br/>(Redacted)"] --> PRE["1. Deterministic Pre-Check<br/>(Schema, as_of Filter, Score Floor)"]
    PRE -->|"Score < Floor (CASE-0043)"| AB["Instant Abstention<br/>(0 LLM tokens, <1 ms)"]
    PRE -->|"Standard Dispute (70% volume)"| FAST["2. Fast / Low-Cost Tier<br/>(Low latency, ~INR 0.35/req)"]
    PRE -->|"Ambiguous / Multi-Policy (30%)"| STRONG["3. Frontier Reasoning Tier<br/>(Higher accuracy on edge cases)"]
    FAST --> V["4. Post-Generation Citation Verifier"]
    STRONG --> V
```

## Model Tier Trade-Off Matrix

| Option | Strengths | Weaknesses | Best Meridian Fit |
| :--- | :--- | :--- | :--- |
| **Deterministic Offline Baseline** | Zero cost, 100% reproducible CI (`0.085 ms` p95) | Cannot paraphrase arbitrary novel prose | Automated CI/CD & offline self-study |
| **Fast Cloud Model (Tier 1)** | Low latency (<1.5s), fits `INR 0.35/req` budget | May need stronger retrieval on ambiguous queries | **Primary Phase 1 production tier** |
| **Frontier Reasoning Model (Tier 2)** | Strongest on multi-policy edge cases (`EVAL-11`) | Higher latency & 5–10× token cost | Escalated complex disputes only |
| **Self-Hosted Open Weights** | Full VPC data control | GPU fixed cost exceeds INR 30k/mo pilot cap | Phase 2+ at high volume (>100k cases/mo) |

## Where It Fails & Anti-Patterns

1. **Choosing the Largest Model for Every Request:** Wastes 80% of inference budget on routine `POL-DEMO v2 §4.2` lookups and breaches the 3.0s p95 latency SLO.
2. **Unpinned Model Aliases (`model: "latest"`):** Silent upstream vendor updates change abstention behavior overnight; always pin immutable snapshot IDs in `release-manifest.json`.

## Hands-On Exercise

Compare the `baseline` and `improved` rows in [`../deliverables/benchmark.csv`](../deliverables/benchmark.csv) and explain why improving retrieval beat upgrading the model.
