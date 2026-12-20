# L05 — Defending Objections & Technical Viva

## Client Decision

Steering Committee members will stress-test your weakest assumptions. How do you answer tough questions concisely without becoming defensive or over-promising?

## The Acknowledge → Evidence → Boundary Pattern

- **CFO asks:** *"Why shouldn't I assume cash realization is only 25%?"*
  - *Answer:* *"That's the exact risk we modeled. At 50% realization, we break even in Month 10–12 (`21.43%–28.57%` ROI); at 25% realization, monthly cash equals monthly OpEx and payback never clears. That's why we tie scaling to Week 10 Gate 5 confirming overtime reduction and ≥ 4.0 net minutes saved before locking in Year-1 run-rate spend."*
- **CRO asks:** *"What if `EVAL-11` misses the top citation on a real customer case?"*
  - *Answer:* *"Our benchmark measured `94.44%` (`17/18`) citation correctness precisely because `EVAL-11` is ambiguous. That residual 5.6% risk is why the AI layer has zero write handles and every note requires a separate Senior Reviewer (`SoD`) before entering the CRM."*
- **Platform VP asks:** *"You didn't run Docker or Terraform apply locally—how ready is this?"*
  - *Answer:* *"We verified all HTTP routing, `/readyz` `503` gating, PII log redaction, and Release A/B/A rollback deterministically in Python. Container build and cloud IaC apply are explicitly marked untested locally and scheduled as the first CI task in Meridian's Docker/cloud runner."*

## Exercise

Practice all 15 executive & technical viva Q&As in [`../deliverables/viva.md`](../deliverables/viva.md) aloud, keeping each answer under 45 seconds.
