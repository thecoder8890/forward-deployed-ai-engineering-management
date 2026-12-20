# L05 — Enterprise ERP/CRM Integration Contracts & Failure Fallbacks

## Client Decision

Meridian's legacy CRM API occasionally stalls for 15 seconds or drops TCP connections mid-response. How do you design the integration contract so the AI assistant never creates duplicate case notes, never corrupts currency decimals, and degrades gracefully during a CRM outage?

## Terminology & First Principles

Enterprise AI rarely fails inside the LLM—it fails at the **boundary with legacy ERP/CRM systems**. Apply four battle-tested distributed-systems rules:

1. **Integer Minor Units (`amount_minor`):** Represent `INR 1,250.00` as integer `125000` (paise) + ISO currency `"INR"` to eliminate IEEE-754 floating-point rounding bugs (`BigDecimal` / minor units in Java).
2. **Idempotency Keys (`approval_id` / `Idempotency-Key`):** Every CRM note write carries a deterministic key so retries after a network timeout execute **at most once**.
3. **Bounded Timeouts & Circuit Breakers:** Cap downstream CRM calls (e.g., 2.5s timeout, max 2 retries with jitter) and fail over to a **read-only advisory banner** if the CRM write endpoint is unavailable.
4. **Correlation IDs (`X-Correlation-Id`):** Propagate one trace ID across Gateway → AI Service → CRM Audit Log without logging PII.

*Java / Spring Boot Parallel:* Direct equivalent of Spring WebClient timeouts + Resilience4j `@CircuitBreaker` + Spring Data `@Version` / idempotency table on a banking REST integration.

### End-to-End Request Sequence (Happy Path, Missing Policy & CRM Outage)

```mermaid
sequenceDiagram
    autonumber
    participant A as Analyst UI
    participant S as Dispute AI Service
    participant R as Policy Index (v2)
    participant CRM as Bank CRM API

    A->>S: POST /v1/disputes/analyze (CASE-0042, X-Correlation-Id)
    S->>R: Filter as_of=2026-03-15 & Top-k Search
    R-->>S: POL-DEMO v2 §4.2
    S-->>A: 200 OK (needs_review, approval_required=true, case_note_written=false)

    Note over A,CRM: Reviewer Approves Note (with Idempotency Key APR-42)
    A->>S: POST /v1/disputes/approve (APR-42, REV-SENIOR-01)
    S->>CRM: POST /crm/notes (Idempotency-Key: APR-42, timeout=2.5s)
    alt CRM Healthy
        CRM-->>S: 201 Created (note_id)
        S-->>A: 200 OK (executed=true, notes_written_total=1)
    else CRM Timeout / 503 Outage
        CRM--xS: Timeout > 2.5s
        S-->>A: 503 Degraded Fallback (Draft preserved; retry safely with same APR-42)
    end
```

## Worked Example — Contract Validation (`src/validate_contract.py`)

- **Valid Input (`CASE-0042`):** `amount_minor = 125000` (int ≥ 0), `currency = "INR"`, `state = "pending"`, `correlation_id = "corr-42"` → **PASSES**.
- **Malformed Input:** `amount_minor = -500` or missing `correlation_id` → **REJECTED** immediately at ingress before reaching the retriever (`tests/test_contract.py`).

## Where It Fails & Anti-Patterns

1. **Retrying Non-Idempotent POSTs:** Blindly retrying a timed-out `POST /crm/notes` without an idempotency key writes 3 identical notes to the customer's dispute record.
2. **Swallowing Outage Errors Silently:** Returning HTTP `200` when the CRM note write actually failed leaves analysts believing the case was updated.

## Hands-On Exercise

Run `python3 -m unittest discover -s modules/02-ai-systems-and-solution-architecture/tests -p "test_*.py" -v` and trace all three scenarios in [`../deliverables/request-sequences.md`](../deliverables/request-sequences.md).
