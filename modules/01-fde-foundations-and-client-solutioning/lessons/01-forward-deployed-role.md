# L01: The Forward Deployed Role

**Client decision:** Meridian Retail Bank's VP of Operations asks you on Day 1: *"Our card-dispute queue is backing up. Can you wire an LLM into our CRM this month so agents close tickets twice as fast?"* Before writing a single line of code, you must clarify what you own, what client teams own, and who is accountable if an AI recommendation is wrong after launch.

## Prerequisites & Glossary
- Prior familiarity with enterprise software roles (e.g., Spring Boot backend engineer vs. Product Manager).
- Review [FDE, CRM, and HITL in GLOSSARY.md](../../../GLOSSARY.md).

## Why This Matters
In traditional enterprise IT, a software engineer builds to a frozen Jira specification and hands off to operations. A **Forward Deployed Engineer (FDE)** embeds directly with the client's operational team to convert an ambiguous business bottleneck into a production system—and remains accountable for measurable adoption, reliability, and feeding reusable patterns back to the core platform. (Publicly, Palantir popularized the Forward Deployed Software Engineer title to contrast embedded engineering delivery on top of an existing platform with slide-deck consulting.)

## Tracing One Support Ticket (`CASE-0042`) Across Roles

Follow `CASE-0042` (two INR 1,250.00 entries at `DEMO-STORE`: `TX-100` pending, `TX-101` settled) from intake to closure:

| Stage | Product Manager | Backend SWE (Java/Spring) | Data Scientist | Support Lead | Forward Deployed Engineer |
|---|---|---|---|---|---|
| **Intake & Triage** | Prioritizes backlog across quarters | Waits for finalized API spec | Requests historical dump | Assigns analyst queue | Shadows analyst; spots pending vs. settled ambiguity |
| **Design & Build** | Writes PRD user stories | Builds CRM REST adapter | Trains/evaluates offline model | Validates policy wording | Connects policy retrieval, CRM read contract & review UI |
| **Launch & Errors** | Tracks adoption KPI | Fixes 500 errors on SLA | Re-tunes offline metrics | Handles escalated customer | Owns end-to-end incident triage, guardrail tuning & playbook |

### Who Owns an Incorrect Recommendation After Launch?
Responsibility is **shared by explicit boundary**, never left vague:
- **FDE owns system behavior:** retrieval accuracy, citation grounding, schema enforcement, abstention when policy is missing, and enforcing that no CRM write happens without human approval.
- **Support Operations / Reviewer owns the final customer decision:** verifying `TX-100`'s posting status and approving or rejecting the drafted note.
- **Compliance owns policy truth:** ensuring `POL-DEMO` v2 is published and superseded v1 is retired.

## Where This Fails & How to Detect It
- **Failure mode ("Hero Consultant Trap"):** The FDE silently accepts responsibility for business policy decisions or ships an unapproved auto-close script.
- **Detection signal:** After launch, analysts rubber-stamp outputs without reading citations, or disputes reopen because policy ownership was never assigned.
- **Trade-off:** Embedding deeply accelerates discovery, but without written ownership boundaries the FDE becomes permanent tier-2 support instead of building a maintainable handoff.

## Independent Exercise
For `CASE-0042`, write a 4-line incident ownership table answering: *"If the assistant wrongly tells an analyst to issue a provisional credit under superseded `POL-DEMO` v1, what is the FDE's immediate action, Compliance's action, and Operations' action?"* Compare your answer with [deliverables/discovery-decisions.md](../deliverables/discovery-decisions.md).
