# L06 — Pre-Release Security & Risk Review (Conditional Approval)

## Client Decision

At Gate 4 (End of Week 8), Meridian's Chief Risk Officer (CRO) and DPO must issue a formal release verdict: **Unconditional Approve**, **Conditional Approve**, or **Block**. How do you assemble a release package that wins a credible **Conditional Approval**?

## Terminology & First Principles

Regulated enterprises rarely issue blanket "Unconditional Approvals" for a first-time AI deployment. A rigorous **Conditional Approval** (`deliverables/release-decision.md`) specifies:
1. **Verified Automated Evidence (`control-evidence.csv`):** Direct traceability from `CTL-01`..`CTL-06` to passing Python tests.
2. **Residual Risks & Compensating Controls:** Transparently disclosing `EVAL-11` (`94.44%` vs `100%` citation correctness) and showing how mandatory Senior Reviewer `SoD` absorbs that 5.6% residual risk.
3. **Blast-Radius Cap & Kill-Switch:** Restricted to 20 trained analysts, advisory drafts only, immediate `read_only` kill-switch on any SEV-1 event.
4. **Pending External Sign-Offs (`CTL-07`):** Explicitly stating that formal DPO/Legal DPA sign-off is required before live customer PII flows.

### Gate 4 Release Review Decision Flow

```mermaid
flowchart TD
    PACK["Gate 4 Evidence Pack<br/>(M03 Data + M04 Eval + M05 HITL +<br/>M06 Rollback + M09 Security Controls)"] --> CHK1{"All Automated Controls<br/>CTL-01..CTL-06 Passing?"}
    CHK1 -->|"No"| BLK["BLOCK RELEASE<br/>(Fix Failing Control First)"]
    CHK1 -->|"Yes"| CHK2{"External Legal / DPO Sign-Off<br/>(CTL-07) & Cloud CI Complete?"}
    CHK2 -->|"Pending (Current State)"| COND["CONDITIONAL APPROVAL<br/>(20-Analyst Advisory Pilot Cap +<br/>SEV-1 Kill-Switch; Hold Live PII Until CTL-07)"]
    CHK2 -->|"Signed & Verified"| FULL["UNCONDITIONAL PILOT GO-LIVE"]
```

## Worked Example — Auditing `deliverables/release-decision.md`

- **Verified locally (`CTL-01`..`CTL-06`):** PII redaction, prompt-injection quarantine, RBAC/SoD, fail-closed HITL approval, idempotent CRM write, and Release A/B/A rollback.
- **Pending externally (`CTL-07`):** Formal Legal/DPO production DPA sign-off.
- **Verdict:** **CONDITIONAL APPROVAL**—allows Phase 1 engineering & cloud CI verification to proceed without falsely claiming legal compliance.

## Where It Fails & Anti-Patterns

1. **Pressuring InfoSec to Waive Controls for a Launch Date:** Destroys long-term executive trust and exposes the bank to regulatory sanctions.
2. **Hiding Residual Risks:** Leaving `EVAL-11` out of the Gate 4 memo guarantees a much harsher audit finding later.

## Hands-On Exercise

Read [`../deliverables/release-decision.md`](../deliverables/release-decision.md) and [`../deliverables/control-evidence.csv`](../deliverables/control-evidence.csv) and verify all four mandatory pilot conditions before entering Module 10.
