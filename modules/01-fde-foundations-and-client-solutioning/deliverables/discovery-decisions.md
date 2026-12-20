# Discovery Decisions & Incident Ownership Log

## Key Decisions Taken in Discovery
1. **Rejected autonomous refund / auto-close bot:** Violates banking authority boundaries; even a 1% error rate across 10,000 monthly cases equals 100 erroneous financial actions/month.
2. **Paired non-AI intake fix with AI policy assistant:** `TKT-004` proved 104 of 120 elapsed minutes were external customer wait for a receipt; an intake checklist addresses wait time while RAG + HITL addresses policy-version accuracy (`TKT-003`, `TKT-010`).
3. **Two-stage pilot rollout:** Read-only shadow drafts in Week 4 satisfy the Sponsor's speed goal while generating empirical evaluation evidence required by Compliance before reviewer-approved CRM writes.

## Post-Launch Incident Ownership (`CASE-0042` Superseded-Policy Example)
If the assistant erroneously cites superseded `POL-DEMO` v1 instead of active v2:
- **FDE:** Immediately roll back/disable affected index version, inspect `effective_from` metadata filter, add regression case to M04 held-out set, and file RCA.
- **Compliance:** Verify `POL-DEMO` v1 status is marked `superseded` in the policy source of truth and audit impacted tickets.
- **Support Operations:** Review affected open cases manually and notify customers only if a wrong action was already approved and sent.
