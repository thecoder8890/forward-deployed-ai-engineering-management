# L01 — Current and Future Processes (Value-Stream Redesign)

## Client Decision

Operations Leadership at Meridian Retail Bank asks: *"Where exactly are our analysts losing 18.42 minutes per dispute, and where should the AI assistant sit so we cut handling time without increasing compliance reopens?"*

## Terminology & First Principles

- **Value-Stream Mapping (As-Is vs. To-Be):** Separates **value-add cognitive work** (interpreting evidence, making a compliance judgment) from **search & swivel-chair waste** (switching across 4 portals, hunting for active policy PDFs, re-typing boilerplate CRM notes).
- **Theory of Constraints:** Automating a fast step while leaving a slow human bottleneck untouched merely piles up work-in-process (WIP) in front of the bottleneck.
- **Theoretical vs. Conservative Net Savings:** Theoretical savings assume zero friction; conservative net savings deduct reviewer verification time, `CASE-0043` abstention fallbacks, and UI context switching so Module 08's ROI model stays CFO-proof.

*Java / Spring Boot Parallel:* Exactly like profiling a slow Spring Boot service with flame graphs before tuning JVM flags—optimizing a 15 ms JSON serializer while a 4-second unindexed SQL query dominates p95 latency produces zero user-visible gain.

### As-Is vs. To-Be Value Stream (`CASE-0042`)

```mermaid
flowchart TB
    subgraph ASIS["As-Is Manual Process (18.42 min mean active touch)"]
        A1["1. Open CRM & Ledger<br/>(3.5 min)"] --> A2["2. Search Intranet PDFs<br/>(6.0 min — v1/v2 risk)"]
        A2 --> A3["3. Manual Evidence Check<br/>(3.5 min)"]
        A3 --> A4["4. Type CRM Note Manually<br/>(5.4 min)"]
    end
    subgraph TOBE["To-Be Assisted Process (Conservative Target: >= 4.0 net min saved)"]
        B1["1. Auto-Ingest Redacted Case<br/>(1.0 min)"] --> B2["2. Grounded RAG Citations<br/>(1.0 min — POL-DEMO v2 §4.2)"]
        B2 --> B3["3. Review Missing Evidence<br/>(1.5 min)"]
        B3 --> B4["4. Mandatory HITL Reviewer Approval<br/>(3.5 min + exception/abstain buffer)"]
    end
```

## Worked Example — Step-by-Step Savings Budget

| Step | As-Is Time | To-Be Best Case | Delta | Why We Budget 4.0 Net Min (Not 11.4) |
| :--- | ---: | ---: | ---: | :--- |
| 1. Intake & lookup | 3.5 min | 1.0 min | -2.5 min | Redacted summary auto-loaded |
| 2. Policy search | 6.0 min | 1.0 min | -5.0 min | Eliminates SharePoint hunting & v1 confusion |
| 3. Evidence gap check | 3.5 min | 1.5 min | -2.0 min | `missing_evidence` surfaced directly |
| 4. Draft & human review | 5.4 min | 3.5 min | -1.9 min | Mandatory Senior Reviewer sign-off + `CASE-0043` fallback buffer |
| **Total** | **18.4 min** | **7.0 min (theoretical)** | **-11.4 min** | **Conservative CFO budget: 4.0 net min/adopted case** |

## Where It Fails & Anti-Patterns

1. **Removing Human Review to Chase Speed:** Violates Compliance Gate 1 and causes reopen rates (`18.18%` baseline) to spike.
2. **Ignoring Abstention Queues:** If `CASE-0043`-style abstentions lack a fast escalation lane to Senior Ops, analysts abandon the tool.

## Hands-On Exercise

Inspect [`../deliverables/workflow-before-after.md`](../deliverables/workflow-before-after.md) and explain what happens to total dispute SLA if reviewer pickup time takes 4 hours despite active touch dropping by 4 minutes.
