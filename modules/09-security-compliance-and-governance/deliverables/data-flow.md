# Data Flow & Trust Boundaries — Meridian Dispute Assistant

```mermaid
flowchart LR
    subgraph Zone1["Zone 1: Core CRM / Analyst UI (Trusted Internal)"]
        U[Analyst Submits CASE-0042]
    end
    subgraph Zone2["Zone 2: Ingress Sanitization & Security Gate"]
        R[PII Redaction<br/>Email / PAN / Phone] --> I[Prompt-Injection Screen<br/>Quarantine if Flagged]
    end
    subgraph Zone3["Zone 3: AI Retrieval & Drafting (Read-Only)"]
        P[(Versioned Policy Index<br/>POL-DEMO v2)] --> D[Grounded Draft + Citations<br/>Zero Write Permissions]
    end
    subgraph Zone4["Zone 4: HITL Approval & Audit Gate"]
        A[Senior Reviewer RBAC + SoD<br/>Unexpired Approval Token] --> W[Idempotent Simulated CRM Note]
        A --> L[(Redacted JSON Audit Log<br/>X-Correlation-Id)]
    end

    U --> R
    I --> D
    D --> A
```

## Key Trust-Boundary Rules

1. **No raw PII crosses into Zone 3 or Zone 4 logs.**
2. **Zone 3 has zero write handles** — it cannot modify CRM records or move funds.
3. **Zone 4 fails closed** on missing approval, expired approval, cross-tenant mismatch, or self-approval.
