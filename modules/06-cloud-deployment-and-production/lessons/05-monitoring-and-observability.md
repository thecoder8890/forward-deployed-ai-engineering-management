# L05: Monitoring and Observability

**Client decision:** Security forbids logging customer names, emails, or card numbers, yet SREs need to debug slow requests and policy mismatches. You must design structured, redacted telemetry connected by `X-Correlation-Id`.

## Six Production Signals (`deliverables/monitoring-guide.md`)
1. **Request Count & Error Rate (`4xx`/`5xx`):** Detects broken clients or CRM `503` spikes.
2. **Latency Percentiles (p50 / p95 / p99):** Tracks SLA compliance (`p95 <= 2,500 ms`).
3. **Policy Index Freshness (`index_age_minutes`):** Alerts if >60 minutes behind Compliance publish timestamp.
4. **Answer Support & Abstention Rate:** Alerts if abstention shifts >10 pp day-over-day or verifier blocks >3% of drafts.
5. **Approval Bypass Count:** Hard invariant — must remain `0`; any `>0` is a SEV-1 page.
6. **Estimated Cost per Completed Case (INR):** Detects token-budget explosions or retry storms.

## Redacted Structured Log Example
```json
{"ts":"2026-03-15T12:00:00Z","correlation_id":"corr-0042","case_id":"CASE-0042","release_id":"rel-2026.03.15-a","status":"needs_review","latency_ms":0.4,"pii_redacted":true}
```
Notice: zero raw emails, zero PANs, zero raw customer prose—yet full traceability from API ingress to tool execution.

## Independent Exercise
Inspect `redact_log_fields()` in `src/service.py` and verify how email addresses and 16-digit card patterns are scrubbed before emission.
