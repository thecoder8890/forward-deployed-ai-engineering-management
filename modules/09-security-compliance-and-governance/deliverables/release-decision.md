# Gate 4 Pre-Release Security & Governance Decision

- **System:** Meridian Retail Bank — Card-Dispute Support Assistant (`rel-2026-03-15-a`)
- **Decision:** **CONDITIONAL APPROVAL (Limited 20-Analyst Assisted Pilot Only)**

## Verified Technical Evidence (Local Automated Suite)

- **Data Hygiene (M03):** Exact row reconciliation (`30 = 24 + 3 + 3`), zero raw emails in outputs, v1/v2 policy retention.
- **Model Grounding (M04):** `100%` recall@3, `94.44%` citation correctness, `100%` abstention on missing policies (`CASE-0043`), `0` forbidden violations.
- **Workflow & Security (M05 / M09):** Tenant isolation, RBAC, Separation of Duties, indirect prompt-injection quarantine, PII log redaction, and fail-closed HITL approval all verified by automated tests.
- **Operational Resilience (M06):** Automated rollback rehearsal (`Release A → faulty Release B 503 → Release A 200`) passed.

## Mandatory Conditions for Pilot Execution

1. **Blast-Radius Cap:** Restricted to 20 trained retail card-dispute analysts; EU cardholders and wire-transfer fraud (`CR-01`) remain strictly out of scope.
2. **Advisory Only:** Zero fund movement or autonomous CRM mutations; every note requires a separate authorized Senior Reviewer (`SoD`).
3. **Kill-Switch:** Immediate switch to `read_only` mode on any SEV-1 event (PII exposure or unauthorized write).
4. **Pending External Governance:** Formal DPO/Legal sign-off (`CTL-07`) is required before connecting live production customer data—synthetic tests do not substitute for legal compliance certification.
