# L05 — Defending Objections & Technical Viva Mastery

## Client Decision

Steering Committee members will probe your weakest assumptions: cash realization (`50%`), the single citation miss (`EVAL-11`), untested Docker/cloud IaC, and why `CR-01` was deferred. How do you answer high-pressure objections in under 45 seconds without getting defensive or over-claiming?

## Terminology & First Principles

Use the three-step **Acknowledge → Evidence → Boundary** pattern:
1. **Acknowledge the risk directly:** Never dismiss a CFO or CRO concern as minor.
2. **Anchor in measured evidence:** Cite exact verified numbers from `benchmark.csv`, `calculator.py`, `rollback-evidence.md`, or `test_security_controls.py`.
3. **State the operational boundary / gate:** Explain the compensating control (`SoD`, Gate 5 stop-loss, `CTL-07` DPO sign-off) that bounds blast radius.

### Three-Step Executive Objection Response Loop

```mermaid
flowchart LR
    OBJ["Executive Objection<br/>(CFO / CRO / VP Platform)"] --> S1["1. Acknowledge Directly<br/>(Validate the exact risk)"]
    S1 --> S2["2. Cite Verified Evidence<br/>(Exact M01-M09 metric or test)"]
    S2 --> S3["3. State Compensating Boundary<br/>(HITL SoD, Gate 5 Stop-Loss, CTL-07)"]
    S3 --> CLOSE["Confirm Alignment & Move Forward<br/>(< 45 seconds total)"]
```

## Worked Examples — Three High-Stakes Viva Defenses (`deliverables/viva.md`)

1. **CFO:** *"What if adoption stalls at 45% and analysts only save 3 minutes?"*
   - **Response:** *"We modeled that exact Conservative downside—it yields `-45.36%` 18-month ROI with no payback. That is why Week 10 Gate 5 is a hard stop-loss: unless pilot telemetry confirms ≥ 4.0 net minutes saved and ≥ 50% trajectory toward 60% adoption, we pause before committing Year-1 OpEx."*
2. **CRO:** *"Citation correctness is 94.44%, not 100%. Why should I approve a pilot?"*
   - **Response:** *"The single miss (`EVAL-11`) is an ambiguous multi-policy query where the right section is still in top-3 (`recall@3 = 100%`). Because the AI layer has zero write handles and every note requires a separate Senior Reviewer (`SoD`), a human verifies citations before any CRM mutation."*
3. **VP Platform:** *"You didn't run Docker build or Terraform apply locally."*
   - **Response:** *"Correct—our offline sandbox had no Docker daemon or cloud credentials, so we disclosed both as untested locally rather than fabricating results. All HTTP routing, `/readyz` `503` gating, and Release A/B/A rollback passed in Python, and Docker/Terraform CI verification is Step 1 before pilot cutover."*

## Where It Fails & Anti-Patterns

1. **Bluffing on Untested Capabilities:** Claiming *"Docker and AWS are all tested"* when asked directly destroys trust permanently.
2. **3-Minute Rambling Monologues:** Keep viva answers crisp (30–45 seconds) and pause to let the executive follow up.

## Hands-On Exercise

Practice all 15 Q&As in [`../deliverables/viva.md`](../deliverables/viva.md) aloud, ensuring every answer follows the Acknowledge → Evidence → Boundary structure.
