# Module 01 Assessment Solutions, Rubric & Remediation Map

## Part A: Multiple Choice Answers (8 Points)

1. **B** — FDEs combine embedded discovery, production engineering, and adoption accountability. *(A/C/D mischaracterize engineering rigor and compliance ownership.)*
2. **B** — Compliance holds regulatory veto power; ignoring them causes late-stage launch blocks. *(A/C/D misunderstand governance.)*
3. **C** — Asking for a concrete recent ticket yields verifiable evidence. *(A/B/D presuppose a specific tool or defect.)*
4. **D** — Only the 16 min of active analyst touch time is addressable by an internal drafting tool; 104 min is external customer wait.
5. **B** — Simpson's paradox: a larger share of faster standard tickets pulls down the unstratified average even when every segment slowed down.
6. **B** — Guardrail breaches override efficiency gains; premature closures inflate rework and customer harm.
7. **B** — Probabilistic models must not autonomously mutate financial ledgers without licensed authority.
8. **C** — Transparent denominator documentation ensures reproducibility without silently distorting data.

## Part B: Scenario Model Answers (12 Points)

- **S1 (4 pts):** Split read-only shadow/draft mode (Week 4, zero CRM writes, builds empirical accuracy data) from reviewer-approved write mode (unlocked only after ≥95% citation accuracy, 0 unauthorized writes on the 24-case held-out set, and signed Compliance approval).
- **S2 (4 pts):** Recommend fixing the deterministic discount-approval workflow / pre-approved authority tiers first rather than building a churn ML model, because discovery showed approval latency—not prediction—is the binding constraint.
- **S3 (4 pts):** Inspect (1) stratified AHT by complexity to rule out mix shift, (2) root-cause audit of reopened tickets (were they premature closures or superseded-policy advice?), and (3) unsupported recommendation rate (`MET-03`). Pause expansion if reopenings stem from assistant errors.

## Part C: Practical Task Scoring Rubric (20 Points)

| Criterion | Full Credit | Partial Credit | Zero Credit |
|---|---|---|---|
| **Baseline Calculations (6 pts)** | Exact `MET-01..04`, stratified std/cmp means, and explicit handling of `TKT-005` & `TKT-004` | Minor rounding error or missing stratification | Uses elapsed clock time blindly or omits math |
| **Scope & Exclusions (5 pts)** | Explicit in-scope workflow + explicit refund/auto-write/PII exclusions | In-scope clear but exclusions vague | Promises autonomous refunds/closure |
| **Stakeholders & Sign-Off (5 pts)** | Clear RACI identifying sponsor + compliance veto + data owners | Lists roles without decision rights | No approver identified |
| **Stop Criteria & Acceptance (4 pts)** | Quantified stop triggers + reproducible second-team check | Qualitative stop criteria only | Missing stop criteria |

## Remediation Map

| Missed Item / Competency | Review Lesson | Alternate Practice Case |
|---|---|---|
| Q1, Q7 (Role & Authority Boundaries) | [L01](../lessons/01-forward-deployed-role.md), [L06](../lessons/06-scope-and-acceptance.md) | [Independent Challenge (AML)](../labs/independent-challenge.md) |
| Q2, S1 (Stakeholders & Governance) | [L02](../lessons/02-stakeholder-mapping.md) | Draft a RACI for a hospital triage assistant |
| Q3, S2 (Discovery & Root Cause) | [L03](../lessons/03-discovery-interviews.md), [L04](../lessons/04-process-and-root-cause.md) | Audit a slow IT helpdesk queue before proposing AI |
| Q4, Q5, Q6, Q8, S3 (Baselines & Guardrails) | [L05](../lessons/05-baselines-and-outcomes.md) | Recompute baselines after removing two complex outliers |
