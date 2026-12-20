# L06 — Pilot Adoption, Champion Networks & Reverse-Shadowing Handoff

## Client Decision

A 94.44%-accurate AI system delivers `0%` ROI if analysts ignore it or if no internal bank engineer knows how to update `POL-DEMO v3` or execute a rollback after the FDE team rolls off in Week 12.

## Terminology & First Principles

- **Workflow-Native Adoption:** Embed the assistant inside the existing CRM case view (zero extra passwords or browser tabs) and deploy **5 trained floor champions** during Week 9–10 to surface daily friction.
- **Measured Adoption Curve:** Track `adopted_cases / total_eligible_cases` weekly against the `20% → 40% → 60%` ramp-up curve modeled in Module 08.
- **Reverse-Shadowing Handoff (Week 11):** Never hand over a static wiki on Friday afternoon. Have the client's own engineers **lead three live operational drills** while FDEs observe silently.

### Week 9–12 Adoption & Reverse-Shadowing Handoff Pipeline

```mermaid
flowchart LR
    W9["Week 9-10 Pilot<br/>20 Analysts + 5 Floor Champions<br/>Track Adoption & Net Min Saved"] --> G5{"Gate 5 Stop-Loss:<br/>>=4.0 min saved, 0 SEV-1?"}
    G5 -->|"Pass"| W11["Week 11 Reverse-Shadowing<br/>(Client Leads, FDE Observes Only):<br/>1. Policy Refresh (M03+M04)<br/>2. Rollback Drill (M06)<br/>3. Access Revocation (M09)"]
    G5 -->|"Fail"| PAUSE["Pause & Remediate Before Scale"]
    W11 -->|"All 3 Drills Passed"| SIGN["Week 12 Operational Sign-Off<br/>(Client Owns RACI & Runbooks)"]
```

## Operational Ownership RACI (Post-Week 12)

| Operational Duty | FDE Team (W1–W12) | Client Platform Eng (Post-W12) | Client Dispute Ops (Post-W12) | Risk & Compliance |
| :--- | :---: | :---: | :---: | :---: |
| Policy PDF ingestion & re-indexing | R | **A / R** | C | I |
| Monthly 24-case eval regression run | R | **R** | **A** | C |
| SEV-1 / SEV-2 rollback execution | R | **A / R** | I | C |
| `AUTHORIZED_REVIEWERS` roster | C | R | **A** | C |

*(R = Responsible, A = Accountable, C = Consulted, I = Informed)*

## Where It Fails & Anti-Patterns

1. **Wiki-Drop Handoffs:** Handing over 40 pages of Markdown without verifying the client team has permissions and muscle memory to run `pipeline.py` and `rollback_rehearsal.py`.
2. **Keeping FDE Admin Keys Active Post-Exit:** Violates least privilege and creates permanent vendor dependency.

## Hands-On Exercise

Inspect [`../deliverables/handoff.md`](../deliverables/handoff.md) and confirm every reverse-shadowing drill maps to an executable script in Modules 03, 04, 06, or 09.
