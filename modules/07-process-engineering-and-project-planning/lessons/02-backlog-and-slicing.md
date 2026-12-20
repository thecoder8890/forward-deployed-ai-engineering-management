# L02 — Backlog Design & Vertical Slicing

## Client Decision

Meridian's Steering Committee refuses to wait 10 weeks for a "big bang" reveal—they want working, policy-cited software by Week 4. How do you translate project goals into a **vertically sliced, risk-prioritized backlog**?

## Terminology & First Principles

- **Horizontal Slicing (Anti-Pattern):** Building all data ingestion in Weeks 1–4, all RAG in Weeks 5–7, and all UI/CRM integration in Weeks 8–10. Integration, schema, and compliance flaws remain invisible until Week 9.
- **Vertical Slicing (FDE Standard):** Shipping a thin, testable end-to-end thread (`CASE-0042` ingest → `POL-DEMO v2 §4.2` citation → HITL approve → `CASE-0043` abstain) by Week 4, then expanding policy coverage, security hardening, and scale in Sprints 3–6.
- **Risk-Adjusted Value Formula:**
  $$\text{Priority Score} = \frac{\text{Business Value (1–5)} + \text{Risk Reduction (1–5)}}{\text{Effort (Story Points)}}$$

*Java / Spring Boot Parallel:* Delivering one complete Spring Boot vertical slice (`Controller → Service → Repository → Integration Test`) for `GET /v1/disputes/{id}` in Sprint 1 rather than spending a month designing 30 JPA tables with zero runnable endpoints.

### Horizontal Anti-Pattern vs. Vertical FDE Slicing

```mermaid
flowchart LR
    subgraph BAD["Horizontal Slicing (High Late-Stage Risk)"]
        H1["W1-W4: Data Lake Only"] --> H2["W5-W8: Prompts Only"] --> H3["W9-W11: UI & CRM Integration<br/>(Surprises discovered too late!)"]
    end
    subgraph GOOD["Vertical Slicing (Selected in deliverables/backlog.csv)"]
        V1["Sprint 1-2 (W1-W4):<br/>Thin End-to-End Slice<br/>(M03 + M04 on CASE-0042/43)"] --> V2["Sprint 3-4 (W5-W8):<br/>HITL + Rollback + Security<br/>(M05 + M06 + M09)"] --> V3["Sprint 5-6 (W9-W12):<br/>20-Analyst Pilot & Handoff"]
    end
```

## Worked Example — Scoring `deliverables/backlog.csv`

| ID | Backlog Story | Value | Risk Red. | Effort (pts) | Priority Score | Sprint | Acceptance Test |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `BL-01` | Ingest `POL-DEMO` v1/v2 + PII redaction | 5 | 5 | 5 | **2.00** | Sprint 1 | `30 = 24 + 3 + 3` & 0 raw emails |
| `BL-03` | Grounded RAG + abstention on 24 eval cases | 5 | 5 | 5 | **2.00** | Sprint 2 | ≥ 90% citation, 100% abstention |
| `BL-10` | Wire fraud + auto provisional credit (`CR-01`) | 3 | 1 | 13 | **0.31** | Deferred | Deferred to Phase 2 via `CR-01` |

## Where It Fails & Anti-Patterns

1. **Unverifiable Stories ("Explore vector DBs — 5 pts"):** Every backlog item must end in a concrete test or signed artifact (`acceptance_test` column).
2. **Ignoring Non-Engineering Dependencies:** Omitting Compliance SME evaluation review (`BL-05`) from the backlog creates invisible schedule slippage.

## Hands-On Exercise

Open [`../deliverables/backlog.csv`](../deliverables/backlog.csv) and trace the critical path from `BL-01` to `BL-08` (20-analyst pilot).
