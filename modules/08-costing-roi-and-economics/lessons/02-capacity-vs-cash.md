# L02 — Capacity Released vs. Realized Cash Benefit

## Client Decision

Operations calculates that saving 4.0 net minutes across 6,000 adopted disputes frees **400 analyst hours per month** (`INR 120,000/mo` at `INR 5/min`). Can you tell the CFO the bank will pocket `INR 120,000/mo` in immediate cash savings?

## Terminology & First Principles

- **Capacity Released (Operational Metric):** Total analyst minutes/hours freed by faster policy retrieval and drafting. Useful for SLA planning and queue absorption, **not** identical to P&L cash.
- **Gross Capacity Value:** $\text{Minutes Released} \times \text{Loaded Cost per Minute}$.
- **Cash Realization Factor ($r \in [0, 1]$):** The conservative fraction of freed capacity that actually translates into **hard cash** (avoided overtime, deferred hiring, or reallocated contractor spend). Fractional minutes saved across 120 analysts rarely convert 1:1 into payroll cuts; Meridian Finance applies **$r = 0.50$ (`50%`)**.

### Value Conversion Waterfall (Capacity → Gross Value → Realized Cash)

```mermaid
flowchart LR
    VOL["10,000 Cases/mo<br/>× 60% Adoption<br/>= 6,000 Adopted Cases"] --> CAP["Capacity Released:<br/>6,000 × 4.0 net min<br/>= 24,000 min (400 hrs/mo)"]
    CAP --> GROSS["Gross Capacity Value:<br/>24,000 min × INR 5/min<br/>= INR 120,000 / mo"]
    GROSS -->|"Apply 50% Realization (r=0.50)<br/>Overtime avoided + deferred hiring"| CASH["Realized Cash Benefit:<br/>INR 60,000 / mo"]
    CASH -->|"Minus INR 30,000/mo OpEx"| NET["Net Operating Benefit:<br/>INR 30,000 / mo"]
```

## Worked Example — Checking Downside Realization ($r = 0.25$)

- At **$r = 0.50$ (Base Case):** Realized benefit = `INR 60,000/mo` → Net operating benefit = `60,000 - 30,000 = +INR 30,000/mo` (breaks even in Month 10).
- At **$r = 0.25$ (No hiring freeze, overtime only):** Realized benefit = `INR 30,000/mo` → Net operating benefit = `30,000 - 30,000 = INR 0/mo` (Month-0 setup of `INR 300,000` is **never** recovered!).
- **Executive Insight:** Separating capacity from cash exposes this exact break-even floor *before* signing a contract.

## Where It Fails & Anti-Patterns

1. **Claiming 100% Cash Realization:** Instant loss of credibility in CFO steering committees—executives know saving 4 minutes per ticket doesn't cut 2.5 headcount on Monday morning.
2. **Mixing Gross and Net Minutes:** Multiplying `11.4` theoretical minutes instead of `4.0` conservative net minutes (after HITL review and `CASE-0043` abstention overhead).

## Hands-On Exercise

Inspect [`../deliverables/investment-memo.md`](../deliverables/investment-memo.md) and verify how `400.0 hrs/mo` capacity released is reported in a separate column from `INR 60,000/mo` realized cash.
