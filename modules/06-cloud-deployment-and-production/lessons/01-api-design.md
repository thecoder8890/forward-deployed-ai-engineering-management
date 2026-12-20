# L01 — API Design, Sync vs. Queued Execution & Stable Error Contracts

## Client Decision

Meridian's support analysts wait on the phone or chat while viewing `CASE-0042`. Should `POST /v1/disputes/analyze` run **synchronously** (blocking HTTP up to 2.5s) or **asynchronously** via a Kafka/SQS job queue? You must choose the interaction model and lock a stable JSON error envelope.

## Prerequisites & Glossary
- [Module 05](../../05-agentic-workflows/README.md) and familiarity with Spring Boot `@RestController` and `ProblemDetail`.

## Terminology & First Principles

- **Synchronous Request-Response (`POST /v1/disputes/analyze`):** Best when latency stays comfortably inside API gateway timeouts (`p95 <= 3.0s`) and the analyst needs immediate feedback on screen.
- **Asynchronous Queue (Kafka / SQS / Worker Pool):** Required for long-running batch jobs (nightly M03 re-indexing, M04 24-case eval sweeps, or multi-document OCR exceeding 15–30 seconds) where synchronous gateways would return `504 Gateway Timeout`.
- **Stable Error Envelope:** Every `4xx` / `5xx` error returns a uniform structure (`error.code`, `error.message`, `error.correlation_id`)—never leaking raw Python stack traces or customer PII.

*Java / Spring Boot Parallel:* `dispatch_http()` in `src/service.py` mirrors Spring `MockMvc` / `@RestControllerAdvice` returning RFC 7807 `ProblemDetail` payloads with `X-Correlation-Id` propagated via SLF4J MDC.

### Synchronous Interactive Path vs. Asynchronous Batch Path

```mermaid
flowchart LR
    UI["Analyst UI<br/>(CASE-0042 Live Call)"] -->|"Sync HTTP (p95 <= 3s)<br/>X-Correlation-Id"| API["Dispute HTTP Service<br/>(/v1/disputes/analyze & /approve)"]
    API -->|"200 OK / 400 / 403 / 503"| UI
    SCHED["Nightly Policy Refresh<br/>& Eval Sweep (>30s)"] -->|"Async Event"| Q[("Kafka / SQS Queue")]
    Q --> WRK["Batch Worker<br/>(M03 pipeline.py + M04 eval_runner.py)"]
    WRK --> IDX[("Versioned Policy Index")]
```

## Worked Example — Stable Error Envelope (`src/service.py`)

- **Request:** `POST /v1/disputes/analyze` missing `question`, with header `X-Correlation-Id: corr-42`.
- **Response (`400 Bad Request`):**
  ```json
  {
    "error": {
      "code": "MISSING_REQUIRED_FIELDS",
      "message": "case_id and question are required",
      "correlation_id": "corr-42"
    }
  }
  ```
- **Interpretation:** Frontend UI and API gateways branch deterministically on `error.code`, while support traces the exact request via `corr-42`.

## Where It Fails & Anti-Patterns

1. **Returning `200 OK` with `{"error": "..."}` Inside:** Breaks load-balancer error-rate alerts and HTTP client retry policies.
2. **Running 45-Second Multi-Step Agents Synchronously:** Causes silent client retries and duplicate downstream writes when gateways time out at 30 seconds.

## Hands-On Exercise

Inspect [`../src/service.py`](../src/service.py) and trace how `dispatch_http()` powers both the live `ThreadingHTTPServer` and sandbox-safe `tests/test_service.py` without code duplication.
