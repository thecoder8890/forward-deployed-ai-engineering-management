# Monitoring & Observability Guide

## 1. Golden Signals & AI-Specific Metrics

| Metric | Source | Pilot SLO / Target | Alert Threshold | Why It Matters |
| :--- | :--- | :--- | :--- | :--- |
| Availability (`/readyz`) | Load balancer probe | ≥ 99.5% (business hours) | 2 consecutive `503` checks | Stops traffic before faulty index serves answers |
| End-to-end p95 Latency | `/metrics` (`latency_ms_samples`) | ≤ 3,000 ms (cloud LLM); ≤ 50 ms (local) | > 5,000 ms for 5 min | Protects analyst workflow ergonomics |
| 5xx Error Rate | `/metrics` (`errors_total / requests_total`) | < 1.0% | > 2.0% over 15 min | Catches upstream CRM/model outages |
| Abstention Rate | `/metrics` (`abstentions_total / requests_total`) | 10% – 30% (expected baseline) | < 2% (over-confident) or > 50% (index broken) | Detects silent retrieval or prompt drift |
| Citation Coverage | Offline/online eval sampler | ≥ 95% on answerable cases | < 90% | Prevents uncited policy advice |

## 2. Structured Logging & PII Redaction

Every HTTP request carries `X-Correlation-Id` (generated if absent, echoed on response, and attached to every JSON log event). Before any log record is emitted, `redact_dict()` scrubs:
- Email addresses → `[REDACTED_EMAIL]`
- 13–19 digit card PAN patterns → `[REDACTED_PAN]`
- Phone numbers → `[REDACTED_PHONE]`

Raw customer prompts, full transaction descriptions, and secret tokens are never written to stdout or centralized log sinks.
