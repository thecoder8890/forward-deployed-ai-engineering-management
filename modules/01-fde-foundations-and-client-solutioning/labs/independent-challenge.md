# Independent Challenge: Anti-Money Laundering (AML) Alert Triage Scoping

## Client Brief *(Fictional)*
A mid-sized commercial bank's Financial Crime team receives 4,000 transaction-monitoring alerts per month. 88% are eventually closed as false positives after an average of 35 minutes of analyst review. The Head of Compliance asks: *"Can we deploy an AI agent to auto-close the obvious false positives so analysts only review the remaining 12%?"*

## Constraints
- Regulator requires an auditable rationale for every closed alert retained for 5 years.
- Missing a true positive carries severe statutory penalties.
- Core transaction data sits in a legacy Oracle warehouse; sanctions lists update daily.

## Your Task
Using [template-charter.md](./template-charter.md), produce an independent 1-page charter that:
1. Reframes "auto-close" into a defensible human-in-the-loop scope (or explains exact conditions required before any automation).
2. Defines 1 primary efficiency metric and 2 mandatory compliance guardrails (with formulas and denominators).
3. Lists 4 stakeholders with RACI decision rights and explicit stop criteria.

## Pass Criteria
- Explicitly excludes autonomous closure of regulated alerts without documented legal/regulator sign-off.
- Separates analyst evidence-gathering time from supervisory sign-off wait time.
- Specifies a false-negative / missed-escalation audit sample as a hard guardrail.
