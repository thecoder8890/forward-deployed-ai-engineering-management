# Operational Handoff & Ownership Transfer Plan

## Objective

Ensure Meridian Retail Bank's Platform Engineering and Dispute Operations teams can independently operate, update, monitor, and roll back the Card-Dispute Assistant after FDE roll-off in Week 12.

## Mandatory Reverse-Shadowing Drills (Week 11)

Before FDE exit sign-off, client staff must lead (with FDEs observing only):

1. **Policy Refresh Drill:** Ingest a synthetic `POL-DEMO v3` update via M03 `pipeline.py`, verify count reconciliation (`input = accepted + duplicates + rejected`), and run M04 `eval_runner.py` to confirm ≥ 90% citation correctness.
2. **Rollback Drill:** Trigger a faulty index release using M06 `rollback_rehearsal.py` and verify automatic restore of `CASE-0042` behavior.
3. **Access & Incident Drill:** Revoke a reviewer from `AUTHORIZED_REVIEWERS`, verify fail-closed denial, and walk through SEV-1 escalation in `incident-runbook.md`.

## Sign-Off Checklist

- [ ] Client Platform Eng owns `release-manifest.json`, CI pipeline, and `/metrics` dashboards.
- [ ] Client Dispute Ops owns `AUTHORIZED_REVIEWERS` roster and monthly 24-case eval sampling.
- [ ] All 3 reverse-shadowing drills completed with zero FDE intervention.
- [ ] Runbooks, ADR-001, and security risk register archived in Client Confluence/Git.
