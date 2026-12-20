# L01 — Current and Future Processes

## Client Decision

Operations Leadership at Meridian Retail Bank asks: *"Where exactly are our analysts losing 18.42 minutes per dispute, and where should the AI assistant sit so we cut handling time without increasing compliance reopens?"*

## Core Concepts & Java Service Parallel

Process engineering maps **value-add time** (reading policy, deciding next action) vs. **wait/search waste** (switching across 4 portals, hunting for the active policy PDF, re-typing CRM notes). Think of it like profiling a slow Spring Boot service with flame graphs before optimizing: optimizing a 20 ms step when a 12-minute human handoff dominates total latency delivers zero business impact.

## Worked Example — Meridian Dispute Flow (`CASE-0042`)

| Step | As-Is (Manual) | As-Is Time | To-Be (With Assistant) | To-Be Time | Delta |
| :--- | :--- | ---: | :--- | ---: | ---: |
| 1. Intake & status lookup | Open CRM + card ledger manually | 3.5 min | Auto-fetch redacted summary | 1.0 min | -2.5 min |
| 2. Policy search | Search intranet PDFs (risk of v1 vs. v2) | 6.0 min | Grounded retrieval cites `POL-DEMO v2 §4.2` | 1.0 min | -5.0 min |
| 3. Evidence gap check | Analyst scans checklist manually | 3.5 min | Assistant lists `missing_evidence` | 1.5 min | -2.0 min |
| 4. Draft & human review | Write CRM note from scratch | 5.4 min | Review cited draft + click Approve | 3.5 min | -1.9 min |
| **Total Active Touch** | **All steps manual** | **18.4 min** | **AI draft + mandatory HITL approval** | **7.0 min** *(pilot target: ≥4 min saved)* | **-11.4 min theoretical / -4.0 min net conservative** |

*Why we budget 4.0 net minutes saved instead of 11.4:* New tools introduce context-switching, exception handling on `insufficient_evidence` (`CASE-0043`), and reviewer verification overhead.

## Where Process Redesign Fails

Automating a step while leaving an upstream approval bottleneck untouched merely moves the queue downstream. Always inspect end-to-end throughput, not just one screen.

## Exercise

Identify one step in the To-Be table where human review cannot be removed under Meridian's compliance rules, and explain what happens to total handling time if reviewer turnaround takes 4 hours. Check your reasoning against [`../deliverables/workflow-before-after.md`](../deliverables/workflow-before-after.md).
