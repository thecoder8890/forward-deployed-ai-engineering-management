# L01 — Data Inventory, Classification & Trust Boundaries

## Client Decision

Meridian Retail Bank's Data Protection Officer (DPO) asks: *"Before we authorize even a 20-analyst pilot, show me every data field crossing a network boundary, its retention period, and proof that customer PII never reaches the AI drafting layer or centralized logs."*

## Terminology & First Principles

- **Data Inventory (`deliverables/data-inventory.csv`):** Complete field-level catalog documenting source system, sensitivity classification (*Internal*, *Pseudonymous*, *Confidential PII*, *PCI Sensitive*), whether it crosses into AI context, redaction rule, retention days, and named data steward.
- **Data Minimization:** The strongest privacy control is **not sending sensitive fields at all**. `CASE-0042` needs `amount_minor`, `currency`, `state`, and `merchant_name`—it has zero operational need for `customer_email`, `phone_number`, or `card_pan`.
- **Trust Boundary:** Any crossing between security zones (Core CRM → Ingress Sanitizer → Read-Only AI Layer → HITL Audit Gate) where authentication, schema validation, and PII scrubbing must be re-enforced.

*Java / Spring Security Parallel:* Exactly like enforcing a DTO projection (`DisputeRedactedDto`) at the boundary of a PCI-DSS Cardholder Data Environment (CDE) so raw PANs and customer emails never enter downstream analytics microservices or Splunk/CloudWatch logs.

### Four-Zone Trust Boundary & Data Minimization Flow

```mermaid
flowchart LR
    subgraph Z1["Zone 1: Core CRM / Ledger (Restricted)"]
        RAW["Full Dispute Record<br/>(case_id, email, PAN, phone, amount_minor)"]
    end
    subgraph Z2["Zone 2: Ingress Sanitization Gate"]
        SCRUB["redact_pii() + Schema Filter<br/>Drop/Mask Email, PAN, Phone"]
    end
    subgraph Z3["Zone 3: Read-Only AI Layer (Zero Write Creds)"]
        AI["Grounded Retrieval & Draft<br/>Sees ONLY Redacted Operational Fields"]
    end
    subgraph Z4["Zone 4: Immutable Audit & HITL Gate"]
        AUD["X-Correlation-Id Logs (0 PII)<br/>+ Senior Reviewer Approval Store"]
    end
    RAW --> SCRUB --> AI --> AUD
```

## Worked Example — Field-Level Classification (`deliverables/data-inventory.csv`)

| Data Field | Classification | Crosses to AI? | Redaction Rule | Retention |
| :--- | :--- | :---: | :--- | :---: |
| `case_id`, `amount_minor`, `tx_state` | Internal Operational | Yes | Pass verbatim (`CASE-0042`, `125000`, `pending`) | 365 days |
| `customer_email` | Confidential PII | **No** | `[REDACTED_EMAIL]` at M03 ingest & M06 log | `0` in AI logs |
| `card_pan` | PCI Sensitive | **No** | `[REDACTED_PAN]` at ingress & log | `0` in AI logs |
| `approval_id`, `reviewer_id` | Audit Metadata | No | Immutable audit trail | 1,825 days (5 yrs) |

## Where It Fails & Anti-Patterns

1. **Redacting Structured Columns Only:** Leaving free-text fields (`question`, `merchant_memo`, exception tracebacks) unscanned leaks emails and card numbers directly into prompts and logs.
2. **Infinite Log Retention:** Storing prompt/response debug payloads forever violates India DPDP purpose limitation and storage bounds.

## Hands-On Exercise

Inspect [`../deliverables/data-inventory.csv`](../deliverables/data-inventory.csv) and [`../deliverables/data-flow.md`](../deliverables/data-flow.md), and verify that all three PII/PCI fields have `crosses_to_ai = No`.
