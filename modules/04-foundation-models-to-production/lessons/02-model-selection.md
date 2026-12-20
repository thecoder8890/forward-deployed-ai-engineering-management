# L02: Model Selection

**Client decision:** Three candidate models are proposed for Meridian's VPC deployment: a large frontier model (highest reasoning, highest cost/latency), a mid-tier model (balanced), and a small self-hosted open-weight model (lowest cost, weaker abstention). There is no single "best" model—you must select using a controlled benchmark.

## Prerequisites & Glossary
- Completed [L01](./01-foundation-models.md).

## Controlled Benchmarking Rules
1. **Freeze inputs & decoding:** Run every candidate on the exact same 24-case evaluation set with the exact same prompt version and `temperature = 0.0`.
2. **Measure five dimensions:** Citation correctness, appropriate abstention, schema validity, p95 latency, and INR cost per request.
3. **Separate measured vs. simulated:** Clearly label offline deterministic simulator results separately from live hosted LLM benchmarks.

## Worked Trade-Off Table *(Illustrative Enterprise Comparison)*

| Candidate | Citation Correctness | Abstention Accuracy | p95 Latency | Est. Cost / Case (INR) | Residency | Decision |
|---|---:|---:|---:|---:|---|---|
| Frontier Model (Private VPC Endpoint) | 97% | 96% | 2,400 ms | 1.15 | VPC Private | Fallback for complex escalations |
| **Mid-Tier Model (Private VPC Endpoint)** | **95%** | **94%** | **1,100 ms** | **0.35** | **VPC Private** | **Primary pilot choice** |
| Small 8B Open Model (Self-Hosted) | 84% | 75% | 450 ms | 0.12* | Self-Hosted | Rejected: fails abstention guardrail |

*\*Excludes fixed GPU hosting cost (~INR 65,000/month).*

## Independent Exercise
If Compliance tightens the abstention guardrail to **≥95%**, which model in the table above must you promote to primary, and how does that change monthly inference spend at 6,000 adopted cases? Check [deliverables/model-card.md](../deliverables/model-card.md).
