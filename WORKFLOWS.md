# End-to-End Operational & Engineering Workflows

This guide consolidates all six required operational, delivery, and CI/CD workflows for the **Meridian Retail Bank Card-Dispute Support Assistant**, linking each visual workflow to its runnable scripts and GitHub Actions automation.

## Automated GitHub Actions Workflows (`.github/workflows/`)

| Workflow File | Trigger | Purpose | Local Equivalent Command |
| :--- | :--- | :--- | :--- |
| [`.github/workflows/ci-validate-and-test.yml`](./.github/workflows/ci-validate-and-test.yml) | `push`, `pull_request`, manual | Validates repo structure/links, runs all 35 unit tests across 9 suites, and executes `run_demo.py` | `python3 shared/tools/validate_repo.py && python3 shared/tools/run_demo.py` |
| [`.github/workflows/ai-quality-and-rollback-gate.yml`](./.github/workflows/ai-quality-and-rollback-gate.yml) | Code/data changes, manual | Enforces M03 reconciliation, M04 eval thresholds (`≥90%` citation, `100%` abstention), M06 rollback, M08 ROI, M09 security | `python3 modules/06-cloud-deployment-and-production/src/rollback_rehearsal.py` |
| [`.github/workflows/policy-refresh-rehearsal.yml`](./.github/workflows/policy-refresh-rehearsal.yml) | Manual (`workflow_dispatch`) | Week 11 reverse-shadowing drill verifying idempotent policy re-indexing + regression eval | `python3 modules/03-data-layer-engineering/src/pipeline.py` |
| [`.github/workflows/container-and-iac-check.yml`](./.github/workflows/container-and-iac-check.yml) | Manual (`workflow_dispatch`) | Builds M06 `Dockerfile` (no push) and runs `terraform validate` (never `apply`) | Requires Docker & Terraform host |

---

## 1. Card-Dispute Triage & HITL Approval Workflow (`M04` + `M05` + `M09`)

```mermaid
stateDiagram-v2
    [*] --> INTAKE: "Analyst submits CASE-0042 / CASE-0043"
    INTAKE --> SCREEN: "M09 PII Redact + Prompt-Injection Screen"
    SCREEN --> QUARANTINE: "Injection Detected (Manual Ops Review)"
    SCREEN --> RETRIEVE: "Clean Input -> M04 as_of Policy Filter"
    RETRIEVE --> ABSTAIN: "Score < Floor (CASE-0043: citations=[])"
    RETRIEVE --> AWAIT_APPROVAL: "Grounded Draft (CASE-0042: POL-DEMO v2 §4.2)"
    AWAIT_APPROVAL --> AWAIT_APPROVAL: "Analyst edits draft (draft_version += 1)"
    AWAIT_APPROVAL --> COMMITTED: "Separate Senior Reviewer approves (Idempotent 1 Note)"
    AWAIT_APPROVAL --> REJECTED: "Reviewer rejects (0 Notes)"
    AWAIT_APPROVAL --> EXPIRED: "now > expires_at (0 Notes)"
    QUARANTINE --> [*]
    ABSTAIN --> [*]
    COMMITTED --> [*]
    REJECTED --> [*]
    EXPIRED --> [*]
```

## 2. Policy Refresh & Versioned Re-Indexing Workflow (`M03` + `M04` + `M07`)

```mermaid
flowchart LR
    P["1. Compliance Publishes Policy Update<br/>(POL-DEMO v2 -> v3)"] --> M03["2. Run M03 pipeline.py<br/>Retain Historical v1/v2 + Section Chunk + SHA-256"]
    M03 --> IDEM["3. Verify Idempotency & Reconciliation<br/>(0 Duplicate Chunks, 0 Raw Emails)"]
    IDEM --> M04["4. Run M04 eval_runner.py<br/>(Citation >= 90%, Abstention = 100%, 0 Forbidden)"]
    M04 -->|"Pass"| MAN["5. Mint New release-manifest.json<br/>(Bundle Code + Prompt + New Policy Index)"]
    M04 -->|"Fail"| BLK["Block Index Promotion & Inspect error-analysis.md"]
```

## 3. Quality-Gated CI/CD & Release Promotion Workflow (`M06`)

```mermaid
flowchart LR
    PR["Pull Request / Policy Update"] --> CI["ci-validate-and-test.yml<br/>(validate_repo + 35 Tests + run_demo)"]
    CI --> GATE["ai-quality-and-rollback-gate.yml<br/>(M03 + M04 + M06 Rollback + M08 + M09)"]
    GATE -->|"All Gates Green"| CAN["Canary Rollout (10% Traffic)<br/>Monitor /readyz, 5xx & Abstention Band"]
    CAN -->|"Healthy"| FULL["Promote 100% Traffic"]
    CAN -->|"503 or Abstention >50% / <2%"| RB["Automatic Rollback to Prior release-manifest.json"]
```

## 4. Incident Response & Atomic Rollback Workflow (`M06` + `M09`)

```mermaid
flowchart TD
    ALT["Alert Fired:<br/>/readyz 503 OR PII Leak OR Abstention Spike"] --> SEV{"Classify Severity"}
    SEV -->|"SEV-1 (PII Leak / Unauth Write)"| S1["1. Switch SERVICE_MODE=read_only Immediately<br/>2. Revoke Write Creds<br/>3. Escalate to InfoSec & DPO <= 15 min"]
    SEV -->|"SEV-2 (/readyz 503 / Bad Citations)"| S2["1. Read rollback_target in release-manifest.json<br/>2. Revert Code + Prompt + Index Atomically<br/>3. Verify CASE-0042 Canary (POL-DEMO v2 §4.2)"]
    SEV -->|"SEV-3 (CRM Timeout / High p95)"| S3["1. Analysts Use Manual Policy Fallback<br/>2. Retry Idempotent Approvals with Same approval_id"]
```

## 5. Mid-Pilot Scope Change Control Workflow (`M07 — CR-01`)

```mermaid
flowchart LR
    REQ["Stakeholder Scope Request<br/>(e.g., CR-01 Wire Fraud + Auto Credit)"] --> AN["FDE Impact Analysis<br/>(Effort, Weeks, Eval Cases, Regulatory Tier)"]
    AN --> DOC["Issue 1-Page change-request.md<br/>Option A: Defer to Phase 2<br/>Option B: Re-Baseline Go-Live & Budget"]
    DOC --> VOTE{"Executive Sponsor Decision"}
    VOTE -->|"Option A"| KEEP["Protect Week 9 Pilot; Log in Post-Pilot Backlog"]
    VOTE -->|"Option B"| RESET["Update twelve-week-plan.md, capacity.csv & Budget"]
```

## 6. Pre-Release Security & Governance Review Workflow (`M09` + `M10`)

```mermaid
flowchart LR
    INV["1. M09 Data Inventory &<br/>Applicability Matrix (DPDP/RBI/NIST)"] --> TEST["2. Automated Control Evidence<br/>(CTL-01..CTL-06 Verified Locally)"]
    TEST --> RISK["3. Risk Register & Residual Mitigation<br/>(EVAL-11 Covered by Senior Reviewer SoD)"]
    RISK --> REV{"4. Gate 4 Risk Committee Review"}
    REV -->|"CTL-07 Pending"| COND["CONDITIONAL APPROVAL<br/>(20-Analyst Advisory Cap + Kill-Switch;<br/>Hold Live PII Until DPO Signs CTL-07)"]
    REV -->|"CTL-07 Signed + Cloud CI Pass"| LIVE["Production Pilot Authorized"]
```
