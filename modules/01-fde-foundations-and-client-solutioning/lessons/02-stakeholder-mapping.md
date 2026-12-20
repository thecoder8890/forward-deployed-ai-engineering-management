# L02: Stakeholders and Decision Rights

**Client decision:** During kickoff at Meridian Retail Bank, the Operations Sponsor wants a live pilot in 4 weeks to cut handling time, while the Compliance Lead refuses to approve any release until citation accuracy is proven above 95% on historical cases. You must map decision rights and resolve the conflict before sprint planning begins.

## Prerequisites & Glossary
- Completed [L01](./01-forward-deployed-role.md).
- Review **RACI** (Responsible, Accountable, Consulted, Informed) and **HITL** in [GLOSSARY.md](../../../GLOSSARY.md).

## How Stakeholder Mapping Works
Every enterprise AI deployment sits at the intersection of four constituencies with different incentives:
1. **Business Sponsor (High Influence, High Interest):** Measured on cost, queue backlog, and time-to-value.
2. **Operations / End Users (Medium Influence, High Interest):** Measured on daily handle time and rework; will abandon tools that add clicks.
3. **Compliance / Security (High Influence, Veto Power):** Measured on zero regulatory breaches and auditability.
4. **Platform / IT Engineering (High Influence, Medium Interest):** Measured on CRM stability, uptime, and security boundaries.

```mermaid
quadrantChart
    title Meridian Bank Stakeholder Influence vs Interest (Fictional)
    x-axis Low Interest --> High Interest
    y-axis Low Influence --> High Influence
    quadrant-1 Manage Closely
    quadrant-2 Keep Satisfied
    quadrant-3 Monitor
    quadrant-4 Keep Informed
    "VP Operations (Sponsor)": [0.90, 0.92]
    "Compliance Lead": [0.78, 0.88]
    "CRM Platform Lead": [0.55, 0.80]
    "Support Team Lead": [0.88, 0.55]
    "Support Analysts": [0.85, 0.35]
    "Finance Partner": [0.42, 0.70]
```

*Text description:* VP Operations and Compliance Lead sit in the top-right "Manage Closely" quadrant; CRM Platform Lead and Finance sit in "Keep Satisfied"; Support Lead and Analysts have high daily interest and must be co-designed with directly.

## Worked Example: RACI Decision Matrix

| Decision Area | FDE | VP Operations | Support Lead | Compliance Lead | CRM Platform Lead |
|---|---|---|---|---|---|
| **Data Access & Redaction** | R | I | C | **A** | C |
| **Offline Eval Thresholds** | R | C | C | **A** | I |
| **Pilot Go / No-Go** | C | **A** | C | **A** (veto) | C |
| **Production Incident Response** | R | I | C | I | **A** |

### Resolving the Speed vs. Evidence Conflict
Instead of splitting the difference blindly, decouple **read-only evidence** from **write authority**:
- **Week 4 milestone (satisfies Sponsor):** Launch a shadow/read-only pilot for 10 analysts where the assistant drafts notes and citations, with zero CRM writes.
- **Release gate (satisfies Compliance):** Require ≥95% citation correctness and 0% unauthorized writes across a 24-case held-out benchmark before enabling reviewer-approved CRM note writes.

## Where This Fails & How to Detect It
- **Failure mode:** Two people are marked "A" (Accountable) without defining veto scope, or IT/CRM Engineering is only consulted in Week 8.
- **Detection signal:** Access tickets sit unapproved for weeks; stakeholders contradict each other in sprint demos.
- **Trade-off:** Formalizing RACI early adds 2–3 days of alignment up front but prevents 4-week late-stage security blocks.

## Independent Exercise
Add a fifth row to the RACI matrix for **Policy Version Retirement (`POL-DEMO` v1 → v2)** and justify who is `R` and who is `A`. Check your answer against [deliverables/stakeholder-map.csv](../deliverables/stakeholder-map.csv).
