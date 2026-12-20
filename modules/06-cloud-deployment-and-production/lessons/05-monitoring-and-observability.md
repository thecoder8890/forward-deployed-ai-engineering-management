# L05 — Structured Logging, AI Observability & PII Redaction

## Client Decision

An analyst reports that `CASE-0042` returned slow responses at 14:22 IST. You need end-to-end observability across HTTP latency, error rates, and AI abstention signals—while guaranteeing **zero customer emails, phone numbers, or card PANs** ever reach your log aggregator.

## Terminology & First Principles

- **Three Pillars + AI Quality Signals:** Combine classic Golden Signals (*Latency, Traffic, Errors, Saturation*) with AI-specific metrics (*Abstention Rate, Citation Coverage, Reviewer Edit/Reject Rate*).
- **Correlation ID Propagation (`X-Correlation-Id`):** Every inbound request receives (or preserves) a trace ID echoed in HTTP response headers and attached to every structured JSON log line.
- **Ingress/Egress Log Redaction (`redact_dict`):** Automatically scrubs emails (`[REDACTED_EMAIL]`), 13–19 digit PANs (`[REDACTED_PAN]`), and phone numbers (`[REDACTED_PHONE]`) before writing any structured event.

### Redacted Telemetry & Alerting Pipeline

```mermaid
flowchart LR
    REQ["HTTP Request<br/>(X-Correlation-Id: corr-42)"] --> SVC["Dispute Service<br/>(src/service.py)"]
    SVC --> RED["redact_dict()<br/>(Scrub Email / PAN / Phone)"]
    RED --> LOG[("Structured JSON Logs<br/>(ts, event, corr_id, release_id, latency_ms)")]
    SVC --> MET["GET /metrics<br/>(requests, errors, abstentions, approvals)"]
    MET --> ALT{"SLO Alert Check<br/>5xx > 2% OR p95 > 5s OR<br/>Abstention > 50% / < 2%"}
    ALT -->|"Breach"| PAGE["Page On-Call + Runbook"]
```

## Worked Example — Verified PII Redaction in `tests/test_service.py`

- **Input:** `CASE-0042` with free-text question containing `"Contact user@meridian-demo.example"`.
- **Log Output (`runtime.logs`):** Emits JSON with `correlation_id: "corr-42"`, `release_id: "rel-2026-03-15-a"`, `question_preview: "... Contact [REDACTED_EMAIL]"`.
- **Automated Assertion:** `assertNotIn("user@meridian-demo.example", log_blob)` and `assertIn("[REDACTED_EMAIL]", log_blob)` both pass.

## Where It Fails & Anti-Patterns

1. **Using `print(request_body)` in Exception Handlers:** Dumps raw unredacted PII directly into stdout/CloudWatch whenever a `400` or `500` occurs.
2. **Ignoring Abstention Rate Alerts:** A 0% abstention rate on live traffic is a red alert for over-confident hallucinations, not a sign of perfection.

## Hands-On Exercise

Read [`../deliverables/monitoring-guide.md`](../deliverables/monitoring-guide.md) and trace how `/metrics` increments `abstentions_total` on `CASE-0043` in `tests/test_service.py`.
