# L01: API Design

**Client decision:** Meridian's support analysts wait on the phone or chat while viewing `CASE-0042`. Should `/analyze` run synchronously (blocking HTTP up to 2.5s) or asynchronously via a Kafka job queue? You must choose the interaction model and define a stable error envelope.

## Prerequisites & Glossary
- [Module 05](../../05-agentic-workflows/README.md) and familiar with Spring Boot `@RestController`.

## Synchronous vs. Queued Execution
- **Synchronous `POST /analyze` (Chosen for interactive triage):** Target p95 ≤ 2.5s; analyst stays on the case screen and receives citations + missing-evidence checklist immediately.
- **Asynchronous queue (Kafka / SQS):** Better for bulk nightly re-indexing (`pipeline.py`) or batch evaluation jobs (`eval_runner.py`), where latency > 10s would time out HTTP gateways.

## Stable Error Envelope (Analogous to Spring `ProblemDetail`)
Every `4xx`/`5xx` response returns a consistent JSON payload with `correlation_id`, `error_code`, and `message` (never raw Python stack traces or customer PII):
```json
{"correlation_id": "corr-0042", "error_code": "VALIDATION_ERROR", "message": "Missing required field: question"}
```

## Independent Exercise
Inspect `src/service.py` and note how it exposes both an optional FastAPI app (`create_fastapi_app()`) and a zero-dependency stdlib `ThreadingHTTPServer` so local tests work cleanly on any machine.
