# L03 — Estimation and Team Capacity

## Client Decision

Engineering estimates 60 story points for the 12-week pilot. Can a 3-person FDE pod + part-time client SMEs actually finish on time, or is the plan silently over-committed?

## Core Formula — Effective Sprint Capacity

$$\text{Net Capacity (hrs/sprint)} = \text{Headcount} \times \text{Days/Sprint} \times \text{Hours/Day} \times \text{Focus Factor} \times \text{Allocation}$$

*Numerical Example (1 two-week sprint = 10 workdays, 8 hrs/day, focus factor 0.75 for meetings/unplanned work):*
- 1 FDE Lead (100% allocated): $1 \times 10 \times 8 \times 0.75 \times 1.0 = 60\text{ hrs/sprint}$
- 1 Compliance SME (20% allocated): $1 \times 10 \times 8 \times 0.75 \times 0.20 = 12\text{ hrs/sprint}$

## The Hidden Bottleneck in Enterprise AI

Engineering capacity is rarely the sole bottleneck. **SME labeling, policy sign-off, and security review** (only 12 hrs/sprint) frequently stall sprints even when engineers have spare hours.

## Worked Example — Spotting Over-Allocation

If Sprint 3 requires 18 hours of Compliance SME review (labeling 24 eval cases + reviewing redaction logs) but only 12 hours are available, Sprint 3 has a **-6 hour deficit** (`150%` utilization) and will slip unless work is shifted to Sprint 2 or a second SME is assigned.

## Where It Fails

Assuming 100% focus factor (80 hrs/sprint per person) or forgetting holidays, incident support, and client CAB (Change Advisory Board) lead times.

## Exercise

Open [`../deliverables/capacity.csv`](../deliverables/capacity.csv), calculate total net engineering hours across Sprints 1–6, and verify whether a 15% contingency buffer remains.
