# L04 — Process Decomposition & Root-Cause Analysis

## Client Decision

Meridian's dispute tickets show an end-to-end SLA of 48 hours, yet analysts claim active work takes under 20 minutes. Where is the actual time going, and which part can an AI assistant realistically improve?

## Terminology & First Principles

- **Active Touch Time:** Minutes an analyst actively spends reading ledgers, searching policies, and drafting notes (`18.42 min` mean in `m01_tickets.csv`).
- **Wait / Queue Time:** Idle elapsed time waiting for customer receipts, merchant settlement (`TX-100` pending → settled), or supervisor queue pickup.
- **Root-Cause Decomposition (5 Whys / Fishbone):** Separates **systemic data/search friction** (fixable by AI + integration) from **external settlement waits** (unfixable by AI).

*Java / Spring Boot Parallel:* Exactly like distributed tracing (`OpenTelemetry` / Zipkin) distinguishing 15 ms of local CPU execution from 1,800 ms of downstream network wait—optimizing CPU won't fix a 1.8s DB lock.

### Active Touch vs. External Wait Decomposition

```mermaid
flowchart LR
    T["Total Dispute Cycle Time<br/>(Hours to Days)"] --> W["External Wait Time<br/>(Merchant settlement, customer docs)<br/>NOT reduced by AI"]
    T --> A["Active Analyst Touch Time<br/>(18.42 min mean in m01_tickets.csv)"]
    A --> A1["Ledger & CRM Lookup<br/>(3.5 min)"]
    A --> A2["Policy PDF Hunting<br/>(6.0 min — Primary AI Target)"]
    A --> A3["Evidence Gap Check<br/>(3.5 min — Secondary AI Target)"]
    A --> A4["Draft & Reviewer Sign-Off<br/>(5.4 min — HITL Required)"]
```

## Worked Example — Root-Cause Trace on Reopened Disputes

- **Observed Symptom:** `18.18%` (`2/11` closed tickets in `m01_tickets.csv`) were reopened after initial handling.
- **Why 1:** Analysts gave inconsistent guidance on duplicate-looking charges.
- **Why 2:** They did not distinguish a `pending` authorization hold from a `settled` capture.
- **Why 3:** `POL-DEMO v1` (superseded) was still returned by keyword intranet search alongside `POL-DEMO v2 §4.2`.
- **Actionable Root-Cause Fix:** Enforce effective-date metadata filtering (`effective_from <= as_of`) in M03/M04 and auto-extract `missing_evidence: ["Final posting status of TX-100"]`.

## Where It Fails & Anti-Patterns

1. **Promising End-to-End SLA Cuts:** Telling the CFO AI will cut a 5-day chargeback cycle to 5 minutes when Visa/Mastercard settlement windows take 3–5 business days regardless of AI speed.
2. **Automating Bad Data:** Wrapping an LLM around a broken intranet folder that still contains superseded `POL-DEMO v1` policies amplifies bad advice faster.

## Hands-On Exercise

Using `shared/data/m01_tickets.csv`, compare average `active_touch_min` for `standard` (`n=7`) vs. `complex` (`n=5`) tickets and explain why complex tickets drive disproportionate escalation risk. Verify your numbers in Lesson 05 and [`../deliverables/metric-dictionary.csv`](../deliverables/metric-dictionary.csv).
