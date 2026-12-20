# System Context & Trust Boundaries

```mermaid
flowchart LR
  A[Support Analyst] --> UI[Reviewer & Analyst UI]
  R[Senior Reviewer] --> UI
  subgraph BankVPC["Trust Boundary: Meridian Bank VPC"]
    UI --> API[Python AI Dispute Assistant API]
    API -- "Read-only (redacted)" --> CRM[Spring Boot CRM Service]
    API -- "Write ONLY with Approval Token" --> CRM
    POL[Compliance Policy Repo] --> ETL[Policy Ingestion & Index]
    ETL --> API
    API --> LOG[Redacted Audit & Telemetry Store]
  end
```

*Text description:* Analysts and Senior Reviewers interact via the UI inside the Bank VPC. The Python AI Dispute Assistant API reads redacted summaries from the Spring Boot CRM, queries the versioned Policy Index, writes redacted audit logs, and may only post a case note to the CRM when accompanied by a signed Reviewer Approval Token.

## Data Ownership & Policy Freshness SLO (`REQ-Q3`)
- **CRM Case Data:** Owned by CRM Platform Lead; redacted before leaving CRM boundary.
- **Policy Corpus (`POL-DEMO`, `POL-TIMELINE`):** Owned by Head of Retail Compliance; `REQ-Q3` requires newly published policy versions to be indexed and queryable within **60 minutes** (verified by automated ingestion freshness check).
