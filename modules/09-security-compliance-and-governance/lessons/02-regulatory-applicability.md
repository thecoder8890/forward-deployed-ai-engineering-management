# L02 — Regulatory Applicability (DPDP, GDPR, HIPAA, EU AI Act)

## Client Decision

A stakeholder asks: *"Is our Card-Dispute Assistant compliant with GDPR, HIPAA, India's DPDP Act, and the EU AI Act?"* How does a disciplined FDE answer accurately?

## Applicability Before Compliance

Never answer "yes, we're compliant." First determine **which frameworks actually apply** based on geography, data type, and decision autonomy:

| Framework | Scope Trigger | Applies to Meridian India Card Pilot? | Engineering Implications |
| :--- | :--- | :---: | :--- |
| **India DPDP Act (2023)** | Processing digital personal data of Data Principals in India | **Yes (Primary)** | Data minimization, purpose limitation, redaction before inference, retention bounds |
| **RBI IT Governance / Outsourcing** | Indian regulated banking IT & model risk | **Yes (Primary)** | Auditability, human accountability, rollback readiness, no unapproved ledger writes |
| **GDPR (EU)** | EU/EEA residents' personal data | Only if EU cardholders included | Lawful basis, automated-decision safeguards (Art. 22), right to explanation |
| **HIPAA (US)** | Protected Health Information (PHI) by US covered entities | **No** (no PHI in card disputes) | Explicitly marked N/A (would trigger for healthcare cases) |
| **EU AI Act** | AI placed on EU market / affecting EU persons | Benchmark / if EU scope | Advisory assistant with HITL avoids fully automated creditworthiness denial, yet transparency & logging remain best practice |

## Where It Fails

Checking "HIPAA Compliant" on a banking app (irrelevant) or claiming "Fully Compliant" based solely on a Python test script (legal over-claim).

## Exercise

Review [`../deliverables/applicability-matrix.csv`](../deliverables/applicability-matrix.csv) and explain why `CR-01` (automated provisional credit) would raise the regulatory risk tier compared to advisory-only drafts.
