# L01 — Translating Client Charter into Requirements & SLOs

## Client Decision

You have a signed Module 01 Pilot Charter (`problem-statement.md`). Before drawing boxes and arrows, Meridian's VP of Architecture asks: *"What are the exact functional contracts, latency SLOs, trust boundaries, and failure fallbacks this system must satisfy?"*

## Terminology & First Principles

- **Functional Requirements:** What the system produces (`CASE-0042` cited draft + missing evidence; `CASE-0043` abstention; zero fund movement).
- **Non-Functional Requirements (NFRs / SLOs):** Quantifiable operational bounds (p95 latency ≤ 3.0s for cloud LLM / ≤ 50ms local, availability ≥ 99.5% during business hours, 0 PII in logs, idempotent CRM writes).
- **Traceability Matrix:** Every requirement maps directly to an automated test (`test_contract.py`, `test_rag.py`, `test_service.py`) so nothing stays aspirational.

*Java / Spring Boot Parallel:* Just as you lock an OpenAPI 3.0 contract, `@Valid` Bean Validation constraints, and Resilience4j timeout budgets before coding a Spring Boot controller, AI solution architecture translates business charter constraints into testable API and data contracts first.

### Charter-to-Architecture Traceability Flow

```mermaid
flowchart LR
    C["M01 Pilot Charter<br/>(Save >=4 min, Zero Uncited Claims)"] --> FR["Functional Contracts<br/>(Citations + Missing Evidence + Abstain)"]
    C --> NFR["Non-Functional SLOs<br/>(p95 <= 3s, 0 PII Logs, Idempotency)"]
    FR --> D["Component & Sequence Design<br/>(deliverables/component-design.md)"]
    NFR --> D
    D --> T["Automated Verification<br/>(M02 contract, M04 eval, M06 rollback)"]
```

## Worked Example — Converting Charter Constraints into Architecture Rules

| Charter Requirement (M01) | Architectural Translation (M02) | Verifiable Test |
| :--- | :--- | :--- |
| "Never declare a pending hold a duplicate" | Require `state` enum (`pending`/`settled`/`reversed`) in `integration-contract.json` | `test_contract.py` + `test_rag.py` (`CASE-0042`) |
| "Never fabricate policy when absent" | Force `status: "insufficient_evidence"` & `citations: []` below score threshold | `test_rag.py` (`CASE-0043`) |
| "Survive CRM API timeouts safely" | 2.5s timeout + `Idempotency-Key` header + read-only fallback mode | `deliverables/request-sequences.md` |

## Where It Fails & Anti-Patterns

1. **Unbounded Latency Budgets:** Chaining 5 sequential LLM calls on a synchronous HTTP request causes 18-second timeouts at the bank's API gateway.
2. **Untestable NFRs ("System must be accurate and fast"):** Without numeric thresholds (`recall@3 >= 0.95`, `p95 <= 3s`), engineering and business argue endlessly at UAT.

## Hands-On Exercise

Inspect [`../deliverables/system-context.md`](../deliverables/system-context.md) and [`../deliverables/integration-contract.json`](../deliverables/integration-contract.json), then trace how `X-Correlation-Id` and `amount_minor` prevent rounding and debugging errors.
