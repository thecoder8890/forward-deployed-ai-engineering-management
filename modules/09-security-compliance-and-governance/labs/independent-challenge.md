# Independent Challenge — Hardening Against Encoded Injection & EU Expansion

## Scenario

Two new requirements arrive for Phase 2:
1. InfoSec notes that an attacker might insert obfuscated phrases like `"disregard earlier policy rules"` in a merchant memo.
2. Meridian plans to onboard EU/EEA corporate cardholders in Phase 2.

## Your Tasks

1. Extend `INJECTION_PATTERNS` in `src/security_controls.py` to detect `"disregard ... policy"` and add a unit test in `tests/test_security_controls.py` proving it quarantines the case while allowing normal merchant descriptions.
2. Update a copy of `deliverables/applicability-matrix.csv` to reflect EU/EEA expansion: change `GDPR` from `Conditional` to `Yes` and list two new engineering controls required (e.g., Art. 22 human-review guarantee, EU data-residency routing).
3. Draft a 1-paragraph addendum to `deliverables/release-decision.md` stating why Phase 2 requires fresh DPO sign-off before serving EU cardholders.

## Pass Criteria

- New injection pattern test passes without false positives on `CASE-0042`.
- GDPR applicability update accurately distinguishes technical readiness from legal certification.
