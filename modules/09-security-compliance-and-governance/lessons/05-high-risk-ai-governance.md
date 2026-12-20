# L05 — High-Risk AI Governance & NIST AI RMF

## Client Decision

Meridian's Risk Committee asks how the bank's AI governance framework (modeled on **NIST AI RMF**: *Govern, Map, Measure, Manage*) scales across domains of different risk severity.

## NIST AI RMF Applied to Meridian

- **Govern:** Named owners (FDE Lead, Compliance SME, Platform Eng), `CR-01` change control, no autonomous financial writes.
- **Map:** Data inventory (`data-inventory.csv`), applicability matrix, explicit scope exclusions.
- **Measure:** M04 24-case evaluation benchmark (`94.44%` citation, `100%` abstention), M06 rollback rehearsal, M09 security tests.
- **Manage:** SEV-1 kill-switch (`read_only` mode), rollback runbook, Week 10 Gate 5 stop-loss.

## Cross-Domain Governance Comparison

| Domain | Example System | Primary Harm if Wrong | Required Governance Controls |
| :--- | :--- | :--- | :--- |
| **Retail Banking Advisory (Meridian)** | Card-dispute draft assistant | Wrong policy guidance or PII leak | Grounded citations, mandatory HITL approval, PII redaction, abstention on missing policy |
| **Medical Imaging Triage (Healthcare)** | Chest X-ray prioritization | Missed critical pathology (false negative) causing delayed clinical care | FDA/CE medical-device pathway, clinical validation across demographic subgroups, radiologist final sign-off, HIPAA PHI safeguards |
| **Defense Object Detection (Safety-Critical)** | Aerial/maritime target classification | Misclassification leading to physical harm or escalation | Strict human-on-the-loop command authority, adversarial robustness & spoofing testing, classified data air-gapping, formal rules-of-engagement audit |

## Key Takeaway

Governance rigor must scale monotonically with **irreversibility and severity of harm**. Never copy a low-risk chatbot checklist onto banking, clinical, or safety-critical domains.

## Exercise

Identify two governance controls required in Medical Imaging Triage that are not needed in Meridian's card-dispute pilot, and two controls shared by all three domains.
