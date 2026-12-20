# L01 — Client Kickoff & Cross-Module Evidence Assembly

## Client Decision

At the end of Week 12, Meridian Retail Bank's Executive Steering Committee (CFO, CRO, Head of Cards, VP Platform Engineering) convenes for a 30-minute Go/No-Go decision on funding Phase 1 rollout (`INR 300,000` setup + `INR 30,000/mo` OpEx cap). How do you unify nine modules of engineering, process, risk, and financial work into one airtight executive dossier?

## Terminology & First Principles

A capstone fails when it reads like nine disconnected lab reports. Forward Deployed Engineers anchor every artifact on **one stable canonical thread (`CASE-0042` + `CASE-0043`)** and map every executive claim to a **runnable file or CSV** in [`../deliverables/evidence-index.md`](../deliverables/evidence-index.md).

*Java / Enterprise Delivery Parallel:* Equivalent to assembling a production Go-Live Readiness Review (ORR) packet linking architecture ADRs, JUnit/integration test reports, load/rollback rehearsals, security pen-test sign-offs, and TCO budgets into one traceable release ticket.

### Modules 01–09 Evidence Convergence into Capstone (`M10`)

```mermaid
flowchart LR
    M1["M01 Charter & Baseline<br/>(18.42 min, 33.33% esc)"] --> CAP["M10 Executive Dossier<br/>(40 Tech / 30 Comm / 30 Econ)"]
    M2["M02 ADR-001 & Contract<br/>(Hybrid RAG + HITL)"] --> CAP
    M3["M03 Data Pipeline<br/>(30=24+3+3, 0 PII)"] --> CAP
    M4["M04 RAG & 24-Case Eval<br/>(94.44% cite, 100% abstain)"] --> CAP
    M5["M05 HITL Workflow<br/>(Idempotent CRM Write)"] --> CAP
    M6["M06 Rollback Rehearsal<br/>(Rel A -> Rel B 503 -> Rel A)"] --> CAP
    M7["M07 12-Week Plan & CR-01<br/>(SME Capacity & Handoff)"] --> CAP
    M8["M08 ROI & Sensitivity<br/>(M10/M12 Payback, 28.57% ROI)"] --> CAP
    M9["M09 Security & Risk<br/>(RBAC/SoD, Injection, CTL-07)"] --> CAP
```

## Worked Example — Checking Evidence Consistency Across Modules

Before stepping into the steering meeting, verify **cross-artifact number parity**:
- Does `executive-summary.md` cite the exact `18.42 min` baseline from `m01_tickets.csv`? **Yes.**
- Does `release-manifest.json` match `benchmark.csv` (`0.9444` citation, `1.0` abstention)? **Yes.**
- Does `investment-memo.md` match `calculator.py` (`28.57%` steady-state, `21.43%` ramp-up, `-45.36%` Conservative)? **Yes.**

## Where It Fails & Anti-Patterns

1. **Stale Slide Numbers:** Presenting a slide deck whose ROI or accuracy figures contradict the latest `calculator.py` or `benchmark.csv` output.
2. **Unverifiable Claims:** Writing *"99% accurate and fully compliant"* with no runnable test or CSV backing it up.

## Hands-On Exercise

Open [`../deliverables/evidence-index.md`](../deliverables/evidence-index.md) and confirm every single row points to an existing, verified artifact in Modules 01–09.
