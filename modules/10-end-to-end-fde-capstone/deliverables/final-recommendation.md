# Final Executive Recommendation — Meridian Retail Bank

## Decision Requested

**CONDITIONAL GO — Authorize Phase 1 Pilot Setup (`INR 300,000` Fixed-Fee Stage-Gate + `INR 30,000/month` recurring OpEx ceiling)** for a 20-analyst assisted card-dispute pilot.

## Mandatory Conditions & Stop-Loss

1. **Governance Sign-Off (`CTL-07`):** DPO and Legal approve production data-processing addendum before any live customer PII is connected.
2. **Scope Discipline (`CR-01`):** Wire-transfer fraud and automated provisional credit remain deferred to Phase 2; zero fund movement in Phase 1.
3. **CI/Cloud Verification:** Execute `Dockerfile` build and Terraform plan/apply in Meridian's approved cloud CI runner before pilot traffic cutover.
4. **Week 10 Gate 5 Stop-Loss:** Pause before full rollout unless pilot telemetry confirms ≥ `4.0 net minutes saved/case`, trajectory toward `60%` adoption, citation correctness ≥ `90%`, and `0` SEV-1 incidents.

## Sign-Off Block

| Stakeholder | Role | Decision Required | Target Date |
| :--- | :--- | :--- | :--- |
| Executive Sponsor | Head of Retail Operations | Approve Phase 1 Charter & `CR-01` deferral | Week 12 + 2d |
| Chief Financial Officer | Finance | Approve `INR 300,000` setup + `INR 30,000/mo` cap | Week 12 + 3d |
| Data Protection Officer | Privacy & Legal | Sign `CTL-07` production DPA | Prior to Live Data |
| VP Platform Engineering | IT / Cloud | Schedule Docker/Terraform CI verification & CAB slot | Week 12 + 5d |
