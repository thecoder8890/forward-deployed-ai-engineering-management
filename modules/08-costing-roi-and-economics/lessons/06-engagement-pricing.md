# L06 — Enterprise Engagement Pricing Models & Incentive Alignment

## Client Decision

Meridian Procurement asks how to contract the 12-week pilot and subsequent steady-state operations: **Time & Materials (T&M)**, **Fixed-Fee Stage-Gate Milestones**, **Managed AI Subscription**, or **Outcome-Based Gainshare**?

## Terminology & First Principles

Pricing models are **risk-allocation contracts**—choosing the wrong model creates perverse incentives between client and delivery team:
- **Time & Materials (T&M):** Client absorbs scope/efficiency risk; works best for short 1–2 week Discovery sprints where data quality is still unknown.
- **Fixed-Fee Stage-Gate Milestones:** Caps client Month-0 exposure (`INR 300,000`) tied to objective exit gates (M07 Gates 1–6), while protecting the delivery team via formal Change Request clauses (`CR-01`) and SME allocation SLAs.
- **Managed AI Subscription (Capped OpEx):** Predictable post-pilot monthly run-rate (`INR 30,000/mo` ceiling with overage alerts).
- **Outcome-Based Gainshare:** Ties vendor fee to a percentage of realized cash savings; fails on first-time pilots whenever baseline attribution or cash realization (`50%`) is disputed.

### Commercial Model Selection & Risk-Allocation Flow

```mermaid
flowchart LR
    PH1["Weeks 1-2 Discovery<br/>(High Unknowns)"] --> TM["Time & Materials<br/>(With Weekly Burn Cap)"]
    PH2["Weeks 3-12 Bounded Pilot<br/>(Clear M07 Gates 1-6)"] --> FF["Fixed-Fee Stage-Gate<br/>(INR 300k Cap + CR-01 Clause)<br/>RECOMMENDED PHASE 1"]
    PH3["Post-Week 12 Run-Rate<br/>(Measured Telemetry)"] --> SUB["Capped Managed OpEx<br/>(INR 30k/mo Ceiling)<br/>RECOMMENDED STEADY STATE"]
    PH3 -.->|"Only After 6+ Months<br/>Audited Attribution"| GS["Outcome Gainshare"]
```

## Pricing Model Comparison

| Model | Client Risk | Vendor Risk | Misaligned Incentive Watch-Out |
| :--- | :---: | :---: | :--- |
| **T&M** | High | Low | Vendor profits from slow delivery without burn caps |
| **Fixed-Fee Stage-Gate** | Low–Medium | Medium–High | Vendor cuts quality corners unless gates enforce M04 eval & M06 rollback |
| **Managed Subscription** | Low | Medium | Token overage shocks if prompt budgets aren't capped |
| **Outcome Gainshare** | Low (if clean) | High | Endless legal arguments over whether AI or queue mix caused savings |

## Where It Fails & Anti-Patterns

1. **Fixed-Fee Without a Change Request Clause:** Absorbing `CR-01` (wire fraud + auto-credit) inside a fixed fee bankrupts the delivery margin and forces rushed engineering.
2. **Gainshare Without Stratified Baseline (`M01`):** Simpson's mix distortion makes attribution impossible to audit fairly.

## Hands-On Exercise

Read [`../deliverables/pricing-comparison.md`](../deliverables/pricing-comparison.md) and explain why pairing **Fixed-Fee Stage-Gate** with **Gate 5 Stop-Loss** aligns CFO, Operations, and FDE incentives simultaneously.
