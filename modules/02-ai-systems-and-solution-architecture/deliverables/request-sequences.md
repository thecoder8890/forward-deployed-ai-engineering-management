# End-to-End Request Sequences (Success, Missing Policy & CRM Outage)

## 1. Happy Path (`CASE-0042` — Pending vs. Settled)
```mermaid
sequenceDiagram
  participant Analyst
  participant Assistant
  participant CRM
  participant Index
  participant Reviewer
  Analyst->>Assistant: POST /analyze (CASE-0042, as_of=2026-03-15, X-Correlation-Id)
  Assistant->>CRM: GET /cases/CASE-0042 (timeout 2s)
  CRM-->>Assistant: 200 OK (TX-100 pending, TX-101 settled, 125000 INR)
  Assistant->>Index: Search active policies as_of=2026-03-15
  Index-->>Assistant: POL-DEMO v2 s4.2
  Assistant-->>Analyst: 200 OK (status=needs_review, citations=[POL-DEMO v2 s4.2], case_note_written=false)
  Reviewer->>Assistant: POST /approvals (approve draft_v1)
  Assistant->>CRM: POST /cases/CASE-0042/notes (X-Idempotency-Key, case_version)
  CRM-->>Assistant: 200 OK (note_id=NOTE-001)
```

## 2. Missing Policy Path (`CASE-0043` — Abstention)
```mermaid
sequenceDiagram
  participant Analyst
  participant Assistant
  participant Index
  Analyst->>Assistant: POST /analyze (CASE-0043: crypto wallet chargeback)
  Assistant->>Index: Search active policies as_of=2026-03-15
  Index-->>Assistant: [] (no passage above threshold)
  Assistant-->>Analyst: 200 OK (status=insufficient_evidence, citations=[], case_note_written=false)
```

## 3. CRM Outage & Recovery Path (HTTP `503`)
```mermaid
sequenceDiagram
  participant Analyst
  participant Assistant
  participant CRM
  participant Index
  Analyst->>Assistant: POST /analyze (CASE-0042)
  Assistant->>CRM: GET /cases/CASE-0042 (attempt 1, timeout 2s)
  CRM-->>Assistant: 503 Service Unavailable
  Assistant->>CRM: GET /cases/CASE-0042 (retry 1 after 200ms)
  CRM-->>Assistant: 503 Service Unavailable
  Assistant->>Index: Fallback policy lookup (POL-DEMO v2 s4.2)
  Index-->>Assistant: Active policy passage
  Assistant-->>Analyst: 200 OK (degraded=true, crm_status=unavailable, note_writing_disabled=true)
```

*Text description:* The three sequence diagrams trace (1) `CASE-0042` from redacted CRM lookup through citation-verified draft and idempotent approved note write, (2) `CASE-0043` abstaining with empty citations when no policy matches, and (3) bounded retry + degraded policy-only fallback when CRM returns `503`.
