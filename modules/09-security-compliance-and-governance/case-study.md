# Case Study — Conditional Go-Live Approval Under Strict Banking Governance

> **Teaching Scenario Notice:** Meridian Retail Bank, Risk Committee dialogue, and audit findings are synthetic teaching materials.

## Context

At Gate 4 (Week 8), Meridian's Chief Risk Officer (CRO) and Data Protection Officer (DPO) reviewed the Card-Dispute Assistant. Two prior AI proposals at the bank had been blocked because teams either claimed "100% GDPR/HIPAA/RBI compliant" without evidence or gave the LLM direct write credentials to core banking APIs.

## How the FDE Won Conditional Approval

Instead of arguing that the LLM was "safe," the FDE presented deterministic, fail-closed engineering controls:
1. **Least-Privilege Architecture:** Zone 3 (AI drafting) holds zero CRM write or ledger credentials.
2. **Testable Controls:** Demonstrated `tests/test_security_controls.py` live—blocking cross-tenant reads (`RETAIL-CARDS` vs `WEALTH-VIP`), blocking self-approval (`SoD`), scrubbing PAN/email/phone PII, and quarantining indirect prompt injections.
3. **Honest Governance Boundaries:** Explicitly marked `HIPAA` as N/A, documented `EVAL-11` residual ambiguity risk, and left `CTL-07` (production DPA sign-off) for Legal/DPO rather than claiming automated tests equal legal compliance.

## Outcome

The Risk Committee granted **Conditional Approval** for the 20-analyst assisted pilot, capped at advisory card-dispute drafts with immediate `read_only` kill-switch protection.
