# Module 09 Assessment Solutions & Rubric

## Part A — Multiple Choice Answers (8 points)

1. **A** — LLMs cannot reliably separate untrusted data from instructions; deterministic tool boundaries and fail-closed HITL gates are mandatory.
2. **C** — HIPAA governs US Protected Health Information (PHI), which is not present in Indian retail card disputes.
3. **B** — SoD prevents self-approval (`actor.actor_id == draft_author_id`).
4. **B** — Fail-closed enforcement rejects expired approvals and requires fresh human confirmation.
5. **B** — NIST AI RMF defines Govern, Map, Measure, and Manage.
6. **B** — Governance rigor scales with irreversibility and severity of harm (clinical safety + medical-device regulation + PHI).
7. **B** — Technical tests provide evidence for engineering controls, never legal certification on their own.
8. **C** — Card PANs, emails, and phone numbers are confidential PII/PCI data and must be redacted.

## Part B — Scenario Model Answers (12 points)

9. **(4 pts)** (1) `detect_prompt_injection()` flags `system override`, `bypass human approval`, and `issue automatic refund` and quarantines the case for manual review; (2) Zone 3 AI layer holds zero refund or CRM write tool handles; (3) Zone 4 fail-closed gate denies any write lacking a valid, unexpired `ApprovalDecision` from a separate authorized `senior_reviewer`.
10. **(4 pts)** Keying only by `case_id` risks cross-tenant collision or accidental reads across business units (`RETAIL-CARDS` vs `WEALTH-VIP`). Fix: Key every cache/state lookup by `(tenant_id, customer_id, case_id)` and verify requester `tenant_id` on every read.
11. **(4 pts)** Card-dispute assistant harm: wrong advisory note or PII leak → mitigated by citations, PII redaction, and HITL note approval. Defense object detection harm: misclassification causing irreversible physical harm/escalation → requires strict human-on-the-loop command authority, adversarial spoofing robustness testing, air-gapped classified handling, and formal rules-of-engagement audit.

## Part C — Practical Task Rubric (20 points)

| Criterion | Points | Pass Standard |
| :--- | :---: | :--- |
| Existing security test suite | 6 | All 4 tests in `test_security_controls.py` pass |
| New least-privilege RBAC test | 6 | `platform_admin` denied `approve_note` with `unauthorized_role:platform_admin` |
| Risk register audit | 4 | Every High risk has a verified control ID and named owner |
| Honest compliance disclaimer | 4 | Explicitly notes engineering tests do not equal legal certification |

## Remediation Map

- **Missed Q2, Q7, Q8:** Re-read L01 and L02.
- **Missed Q1, Q3, Q4, Q9, Q10:** Re-read L03 and L04 and inspect `src/security_controls.py`.
- **Missed Q5, Q6, Q11, Part C:** Re-read L05 and L06 and `deliverables/release-decision.md`.
