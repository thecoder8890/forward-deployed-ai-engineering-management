# L06 — Pre-Release Security & Risk Review

## Client Decision

At Gate 4 (End of Week 8), the Risk Committee must issue one of three formal verdicts for the 20-analyst pilot: **Approve**, **Conditional Approve**, or **Block**.

## Anatomy of a Credible Release Decision

An executive Risk Committee rarely grants a blanket "unconditional approval" for a first-time AI pilot. Instead, a **Conditional Approval** documents:

1. **Verified Technical Controls:** Linked directly to runnable test evidence (`M03`, `M04`, `M05`, `M06`, `M09`).
2. **Residual Risks & Compensating Controls:** E.g., `EVAL-11` ambiguous citation miss (`94.44%` vs `100%`) is mitigated by mandatory human reviewer verification before any CRM note write.
3. **Explicit Pilot Conditions & Blast-Radius Cap:**
   - Limited to 20 trained analysts in shadow/assisted mode.
   - Zero fund movement; `CR-01` remains deferred.
   - Immediate SEV-1 kill-switch (`read_only`) if any PII leak or unauthorized write occurs.
4. **Pending External Sign-Offs:** Formal Legal/DPO review of live production data-processing addendum (cannot be substituted by synthetic tests).

## Exercise

Read [`../deliverables/release-decision.md`](../deliverables/release-decision.md) and [`../deliverables/risk-register.csv`](../deliverables/risk-register.csv) and verify that every High-severity risk has an assigned owner and concrete mitigation.
