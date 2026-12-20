# Module 02 Assessment Solutions, Rubric & Remediation Map

## Part A: Multiple Choice Answers (8 Points)

1. **B** — Re-indexing updated policy docs takes seconds/minutes without model retraining.
2. **B** — Similar text produces similar embeddings; structured metadata filtering (`effective_from`/`effective_to`) enforces version correctness.
3. **B** — Exact state comparisons and minor-unit currency formatting belong in deterministic code.
4. **B** — Near-duplicate leakage causes inflated offline scores that collapse on unseen cases.
5. **B** — Idempotency keys guarantee at-most-once note creation across retries.
6. **C** — `409 Conflict` signals optimistic concurrency mismatch on `case_version`.
7. **B** — Retrieval + deterministic checks still help the analyst; UI must visibly flag degraded mode.
8. **B** — Sensitivity testing proves whether the recommendation is robust or fragile to weight assumptions.

## Part B: Scenario Model Answers (12 Points)

- **S1 (4 pts):** Ingress validates schema + `correlation_id` → date-filtered retrieval searches active policies as of `2026-03-15` → zero relevant chunks pass threshold → abstention gate bypasses generation → returns `status: "insufficient_evidence"`, `citations: []`, `approval_required: false`, `case_note_written: false`, prompting policy review.
- **S2 (4 pts):** Use a 2,000 ms read timeout + 1 bounded retry (200 ms backoff) → log `correlation_id` and `crm_unavailable` (no PII) → switch UI to degraded Policy-Only Search Mode and disable case-note submission until CRM recovers.
- **S3 (4 pts):** Use structured JSON schema prompting + deterministic Pydantic/Python validator with bounded retry first. Revisit fine-tuning only at high volume (>250K cases/month) or strict air-gapped latency where a small dedicated model is economically superior.

## Part C: Practical Task Rubric (20 Points)

| Criterion | Full Credit | Partial Credit | Zero Credit |
|---|---|---|---|
| **Architecture & Trust Boundaries (6 pts)** | Clear context, dual-path RAG, and explicit VPC/approval boundaries | Missing trust boundary or ingestion/query split | Single black-box diagram |
| **3-Path Sequence Trace (6 pts)** | Traces happy path, `CASE-0043` abstention, and CRM 503 fallback | Covers 2 of 3 paths | Missing failure traces |
| **Contract & Validation (4 pts)** | Contract includes correlation ID, idempotency key, minor units, and passing tests | Contract present without tests | Invalid/missing contract |
| **ADR & Sensitivity (4 pts)** | Weighted math verified, 1 weight varied, reversal conditions stated | Matrix without sensitivity check | No ADR or rejected options |

## Remediation Map

| Missed Competency | Review Lesson | Alternate Practice Case |
|---|---|---|
| Q1, Q3, S3 (AI vs. Rules vs. Fine-Tuning) | [L02](../lessons/02-where-ai-helps.md), [L04](../lessons/04-fine-tuning-lifecycle.md) | [Independent Challenge (ERP)](../labs/independent-challenge.md) |
| Q2, Q7, S1 (RAG Dual-Path & Abstention) | [L03](../lessons/03-rag-architecture.md) | Trace a generation timeout with healthy retrieval |
| Q5, Q6, S2 (Enterprise Integration) | [L05](../lessons/05-enterprise-integration.md) | Design a `429` throttle fallback for an ERP OData API |
| Q8 (Build vs. Buy & ADR) | [L06](../lessons/06-build-buy-adapt.md) | Re-weight matrix for a startup with zero compliance rules |
