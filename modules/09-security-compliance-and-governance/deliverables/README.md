# Module 09 Deliverables — Security, Compliance & Governance Pack

## Submission Guide

1. **[data-flow.md](./data-flow.md)** — End-to-end trust-boundary diagram showing PII redaction, injection screening, and HITL gating.
2. **[data-inventory.csv](./data-inventory.csv)** — Field-level data classification, retention, and redaction policy.
3. **[applicability-matrix.csv](./applicability-matrix.csv)** — Regulatory applicability across India DPDP, RBI IT Governance, GDPR, HIPAA, EU AI Act, and NIST AI RMF.
4. **[control-evidence.csv](./control-evidence.csv)** — Traceability matrix linking every security control to runnable Python tests.
5. **[risk-register.csv](./risk-register.csv)** — Ranked risk register with likelihood, impact, compensating controls, and named owners.
6. **[release-decision.md](./release-decision.md)** — Gate 4 Conditional Approval memo for the 20-analyst assisted pilot.

## Acceptance Checklist

- [ ] All 4 tests in `tests/test_security_controls.py` pass (PII redaction, prompt-injection defense, RBAC/SoD/tenant isolation, fail-closed approval).
- [ ] `applicability-matrix.csv` accurately marks HIPAA as N/A for card disputes and avoids claiming legal certification from unit tests alone.
- [ ] `release-decision.md` states explicit pilot conditions, blast-radius cap, and pending Legal/DPO sign-offs.

*Passed forward:* Governance evidence and conditional release verdict feed [Module 10: End-to-End FDE Capstone](../../10-end-to-end-fde-capstone/README.md).
