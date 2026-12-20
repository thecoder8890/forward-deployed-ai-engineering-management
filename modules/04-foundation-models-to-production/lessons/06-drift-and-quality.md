# L06 — Drift Detection, Quality Degradation & Rollback Triggers

## Client Decision

Two months after launch, Meridian launches a new UPI-on-Credit-Card product and updates `POL-DEMO` to `v3`. No Python code changed and HTTP status codes stay `200 OK`, yet analyst overrides jump from 5% to 28%. How do you detect **AI drift** early and define automatic rollback triggers?

## Terminology & First Principles

Traditional Java services fail loudly (`500 Internal Server Error`, `NullPointerException`). AI services fail **silently** via four drift vectors:
1. **Corpus / Policy Drift:** Bank policies change (`v2 → v3`) but `policy_chunks.json` wasn't re-indexed.
2. **Query / Traffic Drift:** New dispute types (e.g., UPI-on-Card) arrive that have no matching policy chunks → abstention spikes legitimately, or hallucinations spike dangerously.
3. **Model Drift:** An unpinned cloud model snapshot silently updates its verbosity or refusal boundary.
4. **Human Behavior Drift:** Reviewer rubber-stamping (approving drafts in < 3 seconds without reading citations).

### Drift Monitoring & Automated Rollback Loop

```mermaid
flowchart LR
    PROD["Live Production Traffic<br/>(X-Correlation-Id Telemetry)"] --> MON["Drift Monitors<br/>1. Abstention Rate (10%-30% band)<br/>2. Reviewer Edit/Reject Rate<br/>3. Monthly 24-Case Eval Replay"]
    MON --> CHK{"Threshold Breached?<br/>(Abstention >50% or <2%,<br/>Citation <90%, Reject >20%)"}
    CHK -->|"Healthy"| KEEP["Continue Normal Operations"]
    CHK -->|"Breached"| ACT["1. Page On-Call FDE / Platform<br/>2. Trigger M06 Atomic Rollback<br/>3. Add Failed Cases to Eval Set"]
```

## Worked Example — Interpreting Abstention Drift Signals

- **Abstention jumps from 22% to 65% overnight:** Indicates either a broken policy index (trigger M06 rollback immediately) or a brand-new unsupported product launch (ingest new policy + label 6 new eval cases).
- **Abstention drops from 22% to 0.5% overnight:** Dangerous **over-confidence / hallucination drift**—the retriever threshold or prompt was likely weakened, causing `CASE-0043`-style cases to fabricate citations.

## Where It Fails & Anti-Patterns

1. **Monitoring Only CPU & HTTP 200s:** A RAG service returning hallucinated policies at 40 ms with `200 OK` looks 100% green on standard infrastructure dashboards.
2. **Static Eval Sets Forever:** Failing to add real production failures (`EVAL-25`, `EVAL-26`...) into the monthly regression suite allows old bugs to resurface.

## Hands-On Exercise

Inspect [`../deliverables/error-analysis.md`](../deliverables/error-analysis.md) and write down the exact alert threshold that distinguishes a broken index from healthy baseline abstention.
