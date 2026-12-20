# L02 — Regulatory Applicability (India DPDP, RBI, GDPR, HIPAA & EU AI Act)

## Client Decision

A senior stakeholder asks in a steering meeting: *"Is our Card-Dispute Assistant compliant with GDPR, HIPAA, India's DPDP Act, and the EU AI Act?"* How do you answer with legal precision—mapping what **applies**, what is **N/A**, and why engineering tests never equal legal certification?

## Terminology & First Principles

- **Applicability Assessment First:** Regulatory obligations depend on **jurisdiction**, **data subject residency**, **data category (financial vs. PHI)**, and **autonomy level (advisory HITL vs. automated financial decision)**.
- **Engineering Controls vs. Legal Compliance:** Passing automated Python tests (`tests/test_security_controls.py`) proves *technical control readiness* on synthetic data; formal legal compliance always requires qualified DPO/Legal review (`CTL-07`).

### Jurisdictional & Domain Applicability Decision Tree

```mermaid
flowchart TD
    SYS["Meridian Phase 1 Pilot<br/>(Indian Retail Card Disputes, Advisory HITL)"] --> Q1{"Indian Data Principals<br/>& Regulated Bank?"}
    Q1 -->|"Yes"| IND["PRIMARY SCOPE:<br/>India DPDP Act 2023 + RBI IT Governance<br/>(Minimization, Auditability, HITL, Rollback)"]
    SYS --> Q2{"EU/EEA Cardholders<br/>Included in Phase 1?"}
    Q2 -->|"No (Excluded)"| EU["GDPR & EU AI Act:<br/>Conditional / Benchmark Only<br/>(Triggers if Phase 2 adds EU)"]
    SYS --> Q3{"US Protected Health<br/>Information (PHI)?"}
    Q3 -->|"No"| HIP["HIPAA: Explicitly N/A<br/>(Do NOT claim HIPAA compliance!)"]
```

## Applicability Matrix (`deliverables/applicability-matrix.csv`)

| Framework | Applies to Phase 1? | Primary Engineering Implications | External Sign-Off |
| :--- | :---: | :--- | :--- |
| **India DPDP Act (2023)** | **Yes (Primary)** | Data minimization, purpose limitation, PII redaction before AI/logs, retention limits | DPO (`CTL-07`) |
| **RBI IT Governance & Model Risk** | **Yes (Primary)** | Immutable audit logs, human accountability, tested rollback (`M06`), zero auto-credit | Risk & Audit |
| **GDPR (EU/EEA)** | Conditional (Excluded in P1) | Lawful basis, Art. 22 automated-decision safeguards if EU cardholders added later | EU DPO if expanded |
| **HIPAA (US)** | **No (N/A)** | No healthcare PHI in card disputes; explicitly marked N/A | None |
| **EU AI Act** | Benchmark | Advisory HITL avoids automated credit denial; adopt transparency & logging as best practice | Advisory |
| **NIST AI RMF** | Yes (Voluntary) | Govern-Map-Measure-Manage structure across risk register & evals | Internal Risk Committee |

## Where It Fails & Anti-Patterns

1. **Checkbox Over-Claiming:** Writing *"100% GDPR, HIPAA, and RBI Compliant"* on a slide when HIPAA does not apply and Legal has not yet signed the production DPA.
2. **Ignoring Autonomy Escalation (`CR-01`):** Adding automated provisional credit moves a system from low-friction *advisory support* into *automated financial decisioning*, dramatically increasing regulatory scrutiny.

## Hands-On Exercise

Review [`../deliverables/applicability-matrix.csv`](../deliverables/applicability-matrix.csv) and trace what changes if Meridian expands Phase 2 to EU corporate cardholders.
