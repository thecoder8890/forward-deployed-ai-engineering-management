# Component Design (Dual-Path RAG + Deterministic Guardrails)

```mermaid
flowchart TB
  subgraph Offline["Offline Policy Ingestion (Module 03)"]
    SRC[Versioned Policies] --> VAL[Schema & PII Validator]
    VAL --> CHUNK[Section Chunker]
    CHUNK --> STORE[(Versioned Chunk Index)]
  end
  subgraph Online["Online Query & Review Path (Modules 04–06)"]
    IN[API Gateway + Correlation ID] --> DET[Deterministic State & Currency Check]
    DET --> RET["Date-Filtered Retriever (as_of)"]
    STORE --> RET
    RET --> GATE{Relevant Policy?}
    GATE -- No --> ABS[Abstain: insufficient_evidence]
    GATE -- Yes --> DRAFT[Draft Generator + Citation Verifier]
    DRAFT --> APPR[Human Approval State Machine]
    APPR -- Approved + Idempotency Key --> CRM[CRM Note Endpoint]
  end
```

*Text description:* Offline ingestion validates and section-chunks versioned policies into a searchable store. Online requests pass through deterministic checks and date-filtered retrieval, abstaining when evidence is missing, or emitting a citation-verified draft gated by the Human Approval State Machine before calling the CRM Note Endpoint.

## Degraded Mode Behavior
- **Generation unavailable:** Deterministic state comparison (`pending` vs. `settled`) and date-filtered policy retrieval continue serving active passages; UI displays `"Drafting unavailable — showing verified policy sections only."`
- **CRM unavailable (`503`):** Assistant switches to Policy-Only Search Mode and disables case-note writes until CRM health recovers.
