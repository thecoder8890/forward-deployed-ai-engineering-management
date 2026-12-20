# L01 — Cost Boundaries: One-Time Setup vs. Monthly Recurring OpEx

## Client Decision

Meridian Retail Bank's CFO asks: *"Your demo runs locally for free. What is the complete, auditable Total Cost of Ownership (TCO) to stand this up in Month 0 and operate it across an 18-month finance horizon?"*

## Terminology & First Principles

Enterprise AI budgets lose credibility when teams price only raw LLM API tokens and hide setup engineering, security review, cloud hosting, and ongoing SME evaluation maintenance. Draw an explicit **cost boundary** separating:
- **Month-0 One-Time Setup ($C_0$):** Data pipeline hardening (`M03`), CRM contract integration (`M02`/`M05`), initial 24-case eval curation (`M04`), security audit prep (`M09`), and champion training (`M07`).
- **Monthly Recurring Run Cost ($C_m$):** Container & database hosting (`INR 12,000/mo`), ongoing SME policy/eval maintenance (`INR 8,000/mo`), and variable inference/token budget (`INR 10,000/mo` cap) = **`INR 30,000/mo`**.
- **No Double Counting:** Never count the same analyst's salary as both a sunk baseline cost and a newly saved budget line unless actual overtime or deferred hiring changes cash flow.

*Java / Spring Boot Parallel:* Exactly like budgeting a production Spring Boot microservice—initial build/CI setup (CapEx) plus monthly ECS/RDS/CloudWatch/on-call OpEx, plus the AI-specific addition of inference tokens and monthly SME eval maintenance.

### 18-Month Total Cost of Ownership (TCO) Boundary

```mermaid
flowchart LR
    TCO["18-Month Total Cost<br/>(INR 840,000)"] --> M0["Month-0 Setup (CapEx)<br/>INR 300,000<br/>(Pipeline, CRM, Eval, Security, Training)"]
    TCO --> OPEX["18 Months Recurring OpEx<br/>18 × INR 30,000 = INR 540,000"]
    OPEX --> F1["Fixed Hosting & Logs<br/>INR 12,000 / mo"]
    OPEX --> F2["SME Policy & Eval Maintenance<br/>INR 8,000 / mo"]
    OPEX --> F3["Variable Inference / Token Cap<br/>INR 10,000 / mo"]
```

## Formula & Worked Example ($H = 18$ Months)

$$\text{Total Cost}_H = C_0 + (H \times C_m) = \text{INR } 300,000 + (18 \times \text{INR } 30,000) = \mathbf{\text{INR } 840,000}$$

## Where It Fails & Anti-Patterns

1. **Token-Only Budgets:** Claiming an AI system costs *"only INR 2,100/month in tokens"* while omitting `INR 20,000/month` of hosting, logging, and SME policy maintenance.
2. **Zero-Cost Open-Weights Myth:** Self-hosting an open-weights model eliminates per-token vendor API bills, but adds fixed GPU cluster rent and SRE maintenance.

## Hands-On Exercise

Inspect [`../deliverables/assumptions.csv`](../deliverables/assumptions.csv) and verify every cost input has an explicit unit (`INR` or `INR/month`) and a named business owner.
