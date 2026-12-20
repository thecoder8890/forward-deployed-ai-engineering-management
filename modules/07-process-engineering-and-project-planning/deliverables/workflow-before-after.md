# Workflow Before & After — Card-Dispute Triage (`CASE-0042`)

## Baseline vs. Target Process

```mermaid
flowchart LR
    subgraph AsIs["As-Is Manual Flow (18.42 min mean active touch)"]
        A1[Open CRM + Ledger<br/>3.5 min] --> A2[Search Intranet PDFs<br/>6.0 min]
        A2 --> A3[Manual Evidence Checklist<br/>3.5 min]
        A3 --> A4[Write CRM Note From Scratch<br/>5.4 min]
    end
    subgraph ToBe["To-Be Assisted Flow (14.4 min conservative / 7.0 min best-case)"]
        B1[Redacted Case Auto-Ingest<br/>1.0 min] --> B2[Grounded RAG + Citation<br/>1.0 min]
        B2 --> B3[Review Missing Evidence<br/>1.5 min]
        B3 --> B4[Human Reviewer Approval<br/>3.5 min + exception buffer]
    end
```

## Non-Negotiable Human-in-the-Loop Controls

- **Mandatory reviewer sign-off:** No CRM case note is committed without an explicit `ApprovalDecision` from an authorized reviewer (`REV-SENIOR-01` or `REV-LEAD-02`).
- **No fund movement:** Provisional credits and chargeback filings remain outside the assistant's scope.
- **Abstention routing:** Cases returning `status: "insufficient_evidence"` (e.g., `CASE-0043`) route directly to Senior Dispute Ops without a drafted recommendation.
