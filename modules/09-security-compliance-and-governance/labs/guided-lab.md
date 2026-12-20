# Guided Lab — Running Security Controls & Auditing Governance Evidence

## Goal

Execute the Module 09 defensive security control tests (PII redaction, indirect prompt-injection screening, RBAC/SoD/tenant isolation, and fail-closed approval) and trace each test to `deliverables/control-evidence.csv` and `deliverables/risk-register.csv`.

## Commands (from Repository Root)

```bash
python3 -m unittest discover -s modules/09-security-compliance-and-governance/tests -p "test_*.py" -v
```

## Verification Steps

1. Confirm all 4 tests in `tests/test_security_controls.py` pass (`OK`).
2. Inspect `deliverables/data-inventory.csv` and verify `customer_email`, `card_pan`, and `phone_number` have `crosses_to_ai = No`.
3. Inspect `deliverables/applicability-matrix.csv` and verify `HIPAA` is marked `No` (not applicable to card disputes) and `CTL-07` in `control-evidence.csv` is honestly marked `pending_external_review`.
4. Read `deliverables/release-decision.md` and confirm the verdict is **Conditional Approval** (not blanket compliance).

## Pass Criteria

- All 4 unit tests pass.
- Every High inherent risk in `risk-register.csv` maps to a tested compensating control and named owner.
