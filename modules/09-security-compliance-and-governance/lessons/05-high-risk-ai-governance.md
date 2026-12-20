# L05 — High-Risk AI Governance, NIST AI RMF & Cross-Domain Risk Reviews

## Client Decision

Meridian's Risk Committee adopts the **NIST AI Risk Management Framework (AI RMF 1.0)** and asks how governance rigor should scale across low-risk internal tools, regulated retail banking advisory, medical imaging triage, and defense object detection.

## Terminology & First Principles

NIST AI RMF organizes ongoing AI governance into four continuous functions:
1. **Govern:** Establish accountability, named risk owners, scope exclusions (`CR-01` deferred), and vendor/IP terms.
2. **Map:** Document context, data inventory (`data-inventory.csv`), regulatory applicability, and potential failure harms.
3. **Measure:** Run quantitative, repeatable benchmarks (`M04` 24-case eval, `M06` rollback rehearsal, `M09` security suite).
4. **Manage:** Deploy compensating controls, blast-radius caps (20 analysts), SEV-1 kill-switches (`read_only`), and Week 10 stop-loss gates.

### NIST AI RMF Lifecycle Applied to Meridian Retail Bank

```mermaid
flowchart LR
    GOV["1. GOVERN<br/>Named Owners, RACI,<br/>Zero Auto-Credit Policy"] --> MAP["2. MAP<br/>Data Inventory, Trust Zones,<br/>DPDP/RBI Applicability Matrix"]
    MAP --> MEA["3. MEASURE<br/>M04 24-Case Eval (94.44% / 100%)<br/>M06 Rollback & M09 Security Tests"]
    MEA --> MAN["4. MANAGE<br/>20-Analyst Cap, SEV-1 Kill-Switch,<br/>Gate 5 Stop-Loss & Risk Register"]
    MAN -.->|"Continuous Drift & Incident Feedback"| GOV
```

## Cross-Domain High-Risk Governance Comparison

| Dimension | Retail Banking Advisory (Meridian) | Medical Imaging Triage (Healthcare) | Defense Object Detection (Safety-Critical) |
| :--- | :--- | :--- | :--- |
| **Primary Harm** | Wrong policy advice or PII leak | Missed pathology (false negative) delaying urgent clinical care | Misclassification causing irreversible physical harm or escalation |
| **Primary Frameworks** | India DPDP, RBI IT Governance, NIST AI RMF | HIPAA PHI, FDA / CE Software-as-a-Medical-Device (SaMD) | Rules of Engagement, classified air-gapping, formal safety verification |
| **Human Authority** | Mandatory Senior Reviewer (`SoD`) before CRM note | Board-certified radiologist retains final diagnostic sign-off | Strict human-on-the-loop command authority; no autonomous lethal action |
| **Unique Validation** | Policy version filtering (`v1` vs `v2`) & abstention | Multi-site clinical subgroup sensitivity/specificity trials | Adversarial spoofing, sensor-degradation & edge-case robustness |

## Where It Fails & Anti-Patterns

1. **Copy-Paste Governance Checklists:** Applying a generic marketing-chatbot checklist to banking, clinical, or defense deployments ignores domain-specific irreversible harms.
2. **Treating Governance as a One-Time Launch Form:** Risk posture changes whenever policies, models, or user cohorts change.

## Hands-On Exercise

Inspect [`../deliverables/risk-register.csv`](../deliverables/risk-register.csv) and verify how each risk maps from *inherent severity* → *compensating control* → *residual severity*.
