# L02 — Backlog and Vertical Slicing

## Client Decision

The steering committee wants to see working software by Week 4 rather than waiting until Week 11 for an all-or-nothing reveal. How should the FDE structure the backlog?

## Horizontal Layers vs. Vertical Slices

- **Horizontal slicing (anti-pattern):** Spend Weeks 1–4 building a generic data lake, Weeks 5–8 tuning prompts, Weeks 9–11 building UI. Risk: integration and policy-grounding failures surface in Week 10.
- **Vertical slicing (FDE standard):** Deliver a thin, end-to-end slice (`CASE-0042` ingest → cite `POL-DEMO v2 §4.2` → draft → human approve) by Week 4, then widen policy coverage, guardrails, and scale iteratively.

*Java Parallel:* Like delivering one working Spring Boot vertical slice (`Controller → Service → Repository → Integration Test`) for `GET /orders/{id}` before building 20 database tables.

## Worked Example — Prioritizing Backlog Items

Using a simple Risk-Adjusted Value formula:
$$\text{Priority Score} = \frac{\text{Business Value (1–5)} + \text{Risk Reduction (1–5)}}{\text{Effort (Story Points)}}$$

| ID | Story | Value | Risk Red. | Effort (pts) | Score | Sprint |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `BL-01` | Ingest `POL-DEMO` v1/v2 with PII redaction | 5 | 5 | 5 | 2.00 | Sprint 1 |
| `BL-02` | Grounded RAG + abstention on `CASE-0042/43` | 5 | 5 | 5 | 2.00 | Sprint 2 |
| `BL-07` | Multi-language Hindi/Tamil UI | 2 | 1 | 8 | 0.38 | Deferred (Post-Pilot) |

## Where It Fails

Over-slicing into tasks that have no verifiable acceptance test (e.g., "Research vector DBs — 5 pts") hides schedule slippage. Every backlog item must end in a runnable check or signed artifact.

## Exercise

Review [`../deliverables/backlog.csv`](../deliverables/backlog.csv) and identify which two backlog items are on the critical path to the Week 6 Shadow Pilot gate.
