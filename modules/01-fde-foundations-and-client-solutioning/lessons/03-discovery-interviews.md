# L03: Discovery Interviews

**Client decision:** You have 45 minutes with four Meridian Bank stakeholders (Operations Sponsor, Support Lead, Compliance Officer, and CRM Engineer). You must extract verifiable facts about why disputes take too long—without letting leading questions bias the room toward a predetermined AI solution.

## Prerequisites & Glossary
- Completed [L02](./02-stakeholder-mapping.md).

## Turning Leading Questions Into Neutral Discovery Questions

| Leading Question (Avoid) | Why It Fails | Neutral Question (Use Instead) |
|---|---|---|
| "Would an AI chatbot cut your dispute time in half?" | Forces agreement with an unvalidated solution | "Walk me through the last duplicate-charge ticket you handled—where did you spend the most minutes?" |
| "Are analysts struggling to find policies?" | Assumes search is the bottleneck | "When you saw `CASE-0042`, which screens or documents did you open before writing your note?" |
| "Can we get full production CRM access next week?" | Triggers defensive refusal | "What approval steps and redaction rules apply before a non-production service reads dispute summaries?" |

## Worked Example: Annotated 4-Role Discovery Transcript *(Fictional)*

1. **VP Operations:** *"Our average handle time is 18 minutes and we need it under 12 minutes by Q3."*
   - **Tag:** `Constraint / Target` + `Assumption` (unverified whether 18 min is active touch time or includes customer wait time).
2. **Support Lead:** *"Yesterday on `CASE-0042`, an analyst waited 15 minutes checking whether `POL-DEMO` v1 or v2 applied to a pending + settled pair. Two cases last week were reopened because someone cited the old 2024 rule."*
   - **Tag:** `Evidence` (concrete recent example showing policy-version confusion causes rework).
3. **Compliance Officer:** *"No tool may auto-issue refunds or write to the CRM without a named reviewer approving the exact draft. Also, card numbers and emails cannot leave the bank VPC."*
   - **Tag:** `Hard Constraint` (authority boundary + data residency).
4. **CRM Engineer:** *"Our Spring Boot Case API handles 200 req/s, returns 503 during nightly batch windows, and has no sandbox for write endpoints yet."*
   - **Tag:** `Evidence` + `Open Question` (exact nightly window hours and sandbox ETA?).

## Cross-Domain Pattern: Churn & AML Discovery (Independent Scenarios)
- **Customer Churn Discovery:** A telecom VP asks for a "churn prediction model." Neutral discovery reveals retention agents already know which accounts will churn—they lack authority to offer contract discounts without manager approval. The bottleneck is approval latency, not prediction accuracy.
- **Anti-Money Laundering (AML) Discovery:** A compliance team asks to "auto-close false-positive alerts with AI." Discovery reveals regulators require auditable reasoning for every closed alert; the viable scope is an evidence-assembly assistant with mandatory human sign-off, never autonomous closure.

## Where This Fails & How to Detect It
- **Failure mode:** Recording stakeholder opinions as facts.
- **Detection signal:** Requirements contain phrases like "users usually..." without a ticket ID, timestamp, or SQL query backing them up.

## Independent Exercise
Rewrite *"Don't you think a RAG system with GPT would fix your reopened tickets?"* into two neutral discovery questions and list what evidence you would ask to inspect afterward. Compare with [assessment/solutions.md](../assessment/solutions.md).
