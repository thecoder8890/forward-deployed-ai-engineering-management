# L05: Enterprise Integration

**Client decision:** Meridian's existing CRM is a Java / Spring Boot microservice backed by PostgreSQL and Kafka. It returns HTTP 503 during nightly batch windows and occasionally retries webhooks twice. You must design the integration contract so the AI assistant degrades gracefully and never writes duplicate case notes.

## Prerequisites & Glossary
- Familiar with REST, Spring Boot, Kafka, and idempotency keys.
- Inspect [deliverables/integration-contract.json](../deliverables/integration-contract.json).

## Where Spring Boot, Kafka, and Python Fit

| Component | Best Runtime | Responsibility |
|---|---|---|
| **CRM Core & Case API** | Java / Spring Boot | System of record, RBAC, case locking, optimistic concurrency (`etag` / `version`) |
| **Policy Change Events** | Kafka (`policy.updated.v1`) | Notifies ingestion pipeline when `POL-DEMO` v2 is published |
| **AI Inference & Retrieval Service** | Python (FastAPI) | Policy indexing, RAG retrieval, schema validation, draft synthesis |
| **Offline Dev / Test Path** | Pure Python (local fixtures) | Zero Kafka/Docker required to test contracts, retrieval, and approval logic |

## Contract Essentials for Regulated Integration
1. **Correlation ID (`X-Correlation-Id`):** Propagated from CRM → Python service → logs so an incident can be traced end-to-end without logging PII.
2. **Idempotency Key (`X-Idempotency-Key`):** Required on every approved case-note write (`approval_id + case_id + draft_version`). Replaying the same request returns the original `200 OK` without inserting a second note.
3. **Optimistic Concurrency (`case_version`):** If another analyst edits the case while a reviewer is approving a draft, the CRM rejects the stale write with `409 Conflict`.
4. **Timeouts & Fallback:** Set a strict `2,000 ms` read timeout on CRM lookups with 1 bounded retry (`200 ms` backoff). On `503 Service Unavailable`, return a degraded response (`crm_status: "unavailable"`) allowing the analyst to paste redacted transaction details manually or view policy passages directly.

## Worked Example: Failure & Recovery Sequence
1. Analyst clicks "Analyze `CASE-0042`".
2. Assistant calls `GET /api/v1/cases/CASE-0042` (timeout `2s`).
3. CRM returns `503` (nightly batch). Assistant retries once; still `503`.
4. Assistant logs `correlation_id` + `crm_read_failed`, falls back to **Policy-Only Search Mode**, and shows a banner: *"CRM temporarily unavailable—showing active `POL-DEMO` v2 passages; case note drafting disabled until CRM recovers."*

## Independent Exercise
Run `python3 -m unittest discover -s modules/02-ai-systems-and-solution-architecture/tests -p "test_*.py" -v` and inspect how `src/validate_contract.py` rejects a negative `amount_minor` or missing `correlation_id`.
