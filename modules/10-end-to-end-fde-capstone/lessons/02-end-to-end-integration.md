# L02 — End-to-End Integration Architecture

## Client Decision

Platform Engineering asks: *"Can you run one single deterministic command from the repository root that proves data ingestion, RAG retrieval, HITL approval, rollback readiness, ROI math, and security controls all agree on `CASE-0042` and `CASE-0043`?"*

## Single-Command Offline Integration (`shared/tools/run_demo.py`)

```mermaid
flowchart LR
    M03[M03 Data Pipeline<br/>30=24+3+3 & 6 chunks] --> M04[M04 RAG + Eval<br/>CASE-0042 cited / CASE-0043 abstain]
    M04 --> M05[M05 HITL Workflow<br/>Approve + Idempotent Replay + Reject]
    M05 --> M06[M06 Rollback Rehearsal<br/>Rel A 200 -> Rel B 503 -> Rel A 200]
    M06 --> M08[M08 Economics<br/>Month-10 Payback & 28.57% ROI]
    M08 --> M09[M09 Security Controls<br/>PII Redact + Injection + RBAC/SoD]
```

*Java Parallel:* Think of `run_demo.py` as an end-to-end Spring Boot `@SpringBootTest` integration suite that verifies every microservice contract together before a release cut.

## Where Integration Fails

Most demo failures come from **schema drift** between modules (e.g., M03 emits `amount_minor` in paise while M04 expects float INR, or M05 changes `draft_version` without updating M06's approve payload). Running `run_demo.py` catches contract drift immediately.

## Exercise

Run `python3 shared/tools/run_demo.py` and verify every stage reports `"passed": true` with zero external network calls.
