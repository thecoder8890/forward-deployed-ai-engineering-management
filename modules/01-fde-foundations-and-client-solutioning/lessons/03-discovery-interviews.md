# L03 — Structured Discovery Interviews (Card Disputes, Churn & AML)

## Client Decision

You have 45 minutes each with Dispute Support, Operations, Compliance, and Engineering. If you ask *"What AI features do you want?"*, you will get wish lists instead of solvable engineering problems. How do you run evidence-backed discovery interviews?

## Terminology & First Principles

Effective FDE discovery follows **Symptom → Artifact → Constraint → Metric**:
1. **Ask about the last 5 real tickets**, not hypothetical averages (*"Walk me through the exact screens you clicked on `CASE-0042` yesterday"*).
2. **Collect primary artifacts** (CSV exports, policy PDFs, escalation logs) to verify claims against data.
3. **Surface hidden exceptions** (e.g., pending authorizations vs. settled charges, outdated intranet PDFs).

### Discovery Interview Funnel

```mermaid
flowchart TD
    Q1["1. Anchor on Recent Cases<br/>(Walk through last 5 tickets)"] --> Q2["2. Inspect Primary Artifacts<br/>(m01_tickets.csv, POL-DEMO v1/v2)"]
    Q2 --> Q3["3. Quantify Friction & Errors<br/>(Touch time, escalations, reopens)"]
    Q3 --> Q4["4. Surface Hard Constraints<br/>(Zero PII logs, HITL approval, no fund moves)"]
    Q4 --> Q5["5. Lock Verifiable Acceptance Criteria<br/>(Problem Statement + Metric Dictionary)"]
```

## Cross-Domain Discovery Comparisons (Independent Scenarios)

| Scenario | Vague Client Request | Evidence-First Discovery Questions | Hidden Operational Reality Uncovered |
| :--- | :--- | :--- | :--- |
| **Card Disputes (Meridian)** | "Cut dispute handling time in half" | "Show me 12 closed tickets and which policy PDF you opened." | Analysts confuse `POL-DEMO v1` vs `v2` and spend 6 min hunting PDFs; `33.33%` escalate. |
| **Enterprise Churn Prevention** | "Predict which accounts will churn" | "Which save-playbooks actually exist 60 days before renewal?" | Predicting churn 5 days before renewal is useless; CSMs need a 90-day early warning tied to usage drops. |
| **Anti-Money Laundering (AML)** | "Use AI to auto-close false alerts" | "What audit trail must an investigator sign for a regulator?" | Auto-closing alerts violates audit policy; AI must assemble evidence dossiers while humans sign closures. |

## Worked Example — Turning Conflicting Quotes into Decisions

- **Support Lead (Simulated):** *"Analysts waste 6 minutes searching SharePoint for duplicate-charge rules."*
- **Compliance (Simulated):** *"Last month two analysts cited superseded `POL-DEMO v1` and told customers to dispute a pending hold prematurely."*
- **Engineering (Simulated):** *"Our CRM API times out occasionally; duplicate POSTs create duplicate case notes."*
- **Synthesized Discovery Output:** Every requirement maps directly to a later module: effective-date filtering (`M03/M04`), idempotent CRM writes (`M05`), and read-only fallback on CRM outage (`M02/M06`).

## Where It Fails & Anti-Patterns

1. **Leading with a Solution:** Pitching "Let's deploy a multi-agent LLM" before verifying whether a deterministic SQL filter or policy search solves 80% of the pain.
2. **Trusting Memory Over Logs:** Relying on *"I think tickets take 30 minutes"* instead of measuring `m01_tickets.csv` (`18.42 min` mean).
3. **Skipping Exception Paths:** Only asking about the happy path and missing cases where no policy exists (`CASE-0043`).

## Hands-On Exercise

Read [`../deliverables/discovery-decisions.md`](../deliverables/discovery-decisions.md) and draft 3 evidence-seeking questions you would ask Meridian's Card Ledger Engineer before signing off on data contracts.
