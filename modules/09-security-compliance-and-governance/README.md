# Module 09: AI Security, Compliance & Governance

- **Duration:** 12 hours (5h guided reading + 5h applied work & labs + 2h assessment)
- **Prerequisites:** [Module 08: Costing, ROI & AI Economics](../08-costing-roi-and-economics/README.md).
- **Previous:** [Module 08](../08-costing-roi-and-economics/README.md) | **Next:** [Module 10: End-to-End FDE Capstone](../10-end-to-end-fde-capstone/README.md)

> **Governance Disclaimer:** This module provides engineering governance patterns for self-study. Completing a checklist or passing automated unit tests does **not** constitute legal certification or regulatory compliance; formal sign-off always requires qualified Legal, Privacy, and Information Security officers.

## Measurable Learning Outcomes

1. Map every data element entering and leaving the Card-Dispute Assistant across trust boundaries in a Data Flow & Data Inventory.
2. Assess regulatory applicability across India's DPDP Act, GDPR, HIPAA, EU AI Act, and NIST AI RMF without over-claiming compliance.
3. Implement and test defensive AI security controls (`src/security_controls.py`): role-based access & tenant isolation, PII redaction, indirect prompt-injection defense, and fail-closed human approval.
4. Conduct high-risk domain governance reviews (contrasting retail banking advisory with medical imaging triage and defense object detection).
5. Assemble a Control Evidence matrix, Risk Register, and Conditional Release Decision memo for a bank's Risk Committee.

## Ordered Lesson Sequence

1. [L01 — Data Inventory & Trust Boundaries](./lessons/01-data-inventory.md)
2. [L02 — Regulatory Applicability (DPDP, GDPR, HIPAA, EU AI Act)](./lessons/02-regulatory-applicability.md)
3. [L03 — Threat Modeling & Prompt-Injection Defense](./lessons/03-threat-modeling-and-prompt-injection.md)
4. [L04 — Access Control, Tenant Isolation & Redaction](./lessons/04-access-control-and-redaction.md)
5. [L05 — High-Risk AI Governance & NIST AI RMF](./lessons/05-high-risk-ai-governance.md)
6. [L06 — Pre-Release Security & Risk Review](./lessons/06-release-review.md)

## Labs, Code, Case Study & Assessment

- **Labs:** [Guided Lab](./labs/guided-lab.md) | [Independent Challenge](./labs/independent-challenge.md)
- **Code & Tests:** [`src/security_controls.py`](./src/security_controls.py) | [`tests/test_security_controls.py`](./tests/test_security_controls.py)
- **Case Study:** [Conditional Go-Live Approval Under Strict Banking Governance](./case-study.md)
- **Assessment (40 pts):** [Questions](./assessment/questions.md) | [Solutions & Rubric](./assessment/solutions.md)
- **Review & Sources:** [One-Page Revision](./revision.md) | [References](./references.md)

## Final Deliverables (`deliverables/`)

- [Deliverables Guide & Acceptance Checklist](./deliverables/README.md)
- [data-flow.md](./deliverables/data-flow.md) | [data-inventory.csv](./deliverables/data-inventory.csv) | [applicability-matrix.csv](./deliverables/applicability-matrix.csv) | [control-evidence.csv](./deliverables/control-evidence.csv) | [risk-register.csv](./deliverables/risk-register.csv) | [release-decision.md](./deliverables/release-decision.md)

*Outputs passed forward:* Control evidence and conditional release approval feed [Module 10: End-to-End FDE Capstone](../10-end-to-end-fde-capstone/README.md).

## Completion Checklist

- [ ] Read L01–L06 and reviewed how indirect prompt injection is neutralized without blocking legitimate `CASE-0042` analysis.
- [ ] Ran `python3 -m unittest discover -s modules/09-security-compliance-and-governance/tests -p "test_*.py" -v`.
- [ ] Inspected `deliverables/risk-register.csv` and `deliverables/release-decision.md`.
- [ ] Scored at least 32/40 on the Module 09 assessment.
