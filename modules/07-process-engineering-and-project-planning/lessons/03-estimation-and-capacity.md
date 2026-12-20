# L03 — Estimation, Team Capacity & SME Bottlenecks

## Client Decision

Engineering estimates 39 story points across Sprints 1–6. Can a 3-person FDE pod plus part-time Client Platform and Compliance SMEs actually deliver on time without silent burnout or hidden queues?

## Terminology & First Principles

- **Focus Factor (`0.75`):** Real teams never get 8 uninterrupted coding hours per day; ceremonies, code reviews, incident triage, and Slack consume ~25% of nominal hours.
- **Net Sprint Capacity Formula:**
  $$\text{Net Capacity (hrs/sprint)} = \text{Headcount} \times \text{Days/Sprint} \times \text{Hours/Day} \times \text{Focus Factor} \times \text{Allocation}$$
- **The Enterprise AI Bottleneck Rule:** Engineering capacity is rarely the tightest constraint—**part-time Compliance SMEs (20%–25% allocation)** and **CAB review windows** dictate true critical-path speed.

### Sprint Capacity & Bottleneck Detection Flow

```mermaid
flowchart LR
    HC["Headcount × 10 Days × 8 Hrs<br/>× 0.75 Focus × Allocation"] --> CAP["Net Hours Available<br/>FDE Pod (3 @ 100%): 180 hrs<br/>Platform Eng (1 @ 40%): 24 hrs<br/>Compliance SME (1 @ 20%): 12 hrs"]
    CAP --> CMP{"Compare Planned vs.<br/>Available Hours"}
    CMP -->|"<= 85% (Healthy Buffer)"| OK["Green: Safe Contingency"]
    CMP -->|"86% - 95% (Watch / High Risk)"| RISK["Amber: Sprint 3 SME = 93.3%<br/>(Bump to 25% or pull work to S2)"]
    CMP -->|"> 95% (Over-Committed)"| REPLAN["Red: Re-sequence or Descope"]
```

## Worked Example — Reconciling Sprint 3 (`deliverables/capacity.csv`)

- **FDE Pod (3 engineers, 100% allocation):** $3 \times 10 \times 8 \times 0.75 \times 1.00 = \mathbf{180\text{ hrs/sprint}}$; planned = `152 hrs` (`84.4%` utilization — healthy buffer).
- **Compliance SME (1 SME, initially 20%):** $1 \times 10 \times 8 \times 0.75 \times 0.20 = \mathbf{12\text{ hrs/sprint}}$. Sprint 3 requires `14 hrs` (auditing 24 eval cases + redaction logs) → **116.7% over-committed!**
- **Mitigation Applied:** Increase SME allocation to `25%` in Sprint 3 (`15 hrs` available → `14/15 = 93.3%`, flagged `high_risk`) and pre-label half the cases in Sprint 2.

## Where It Fails & Anti-Patterns

1. **Planning at 100% Utilization:** Zero buffer for a single sick day, unexpected `POL-DEMO` revision, or firewall ticket.
2. **Modeling Only Developer Hours:** Forgetting Client Platform Eng (`40%–80%`) and Dispute Ops Champions (`15%`) who own deployment and adoption.

## Hands-On Exercise

Open [`../deliverables/capacity.csv`](../deliverables/capacity.csv), sum total FDE net hours across Sprints 1–6 (`1,026 hrs`), and verify which sprint has the highest utilization risk.
