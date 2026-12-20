# L06 — Deployment Strategies, Automated Rollback & Incident Recovery

## Client Decision

Meridian's VP of Platform Engineering refuses to approve production go-live until you **demonstrate an automated rollback** under a faulty release (`Release A → faulty Release B → restored Release A`) and prove `CASE-0042` behavior is restored byte-for-byte.

## Terminology & First Principles

- **Blue-Green Deployment:** Run Release A (Blue) and Release B (Green) side-by-side; cut traffic only after `/readyz` returns `200` and canary checks pass. Instant rollback = flip router back to Blue.
- **Canary Rollout:** Shift 10% → 50% → 100% of traffic while monitoring error rate and abstention rate; auto-abort on threshold breach.
- **Fail-Closed Rollback Rehearsal (`src/rollback_rehearsal.py`):** Never assume rollback works—rehearse it automatically in CI before launch and archive measured evidence (`deliverables/rollback-evidence.md`).

### Automated Release A → Faulty Release B → Rollback Sequence

```mermaid
sequenceDiagram
    autonumber
    participant CD as Deployment Controller
    participant A as Release A (Verified v2 Index)
    participant B as Release B (Corrupt Index)

    CD->>A: Probe /healthz & /readyz + CASE-0042
    A-->>CD: 200 OK (needs_review, POL-DEMO v2 §4.2)
    Note over CD,B: Promote Release B (checksum_mismatch / empty index)
    CD->>B: Probe /healthz & /readyz + CASE-0042
    B-->>CD: /healthz 200 | /readyz 503 | /analyze 503 SERVICE_NOT_READY
    Note over CD: /readyz != 200 -> Trigger Automatic Rollback!
    CD->>A: Restore Release A Bundle (Code + Prompt + Verified Index)
    A-->>CD: 200 OK (Exact POL-DEMO v2 §4.2 Citations Restored)
```

## Worked Example — Verified Rehearsal Evidence (`deliverables/rollback-evidence.md`)

Running `python3 modules/06-cloud-deployment-and-production/src/rollback_rehearsal.py` produced:
1. **Stage 1 (Release A):** `/healthz = 200`, `/readyz = 200`, `CASE-0042` → `200` (`needs_review`, `POL-DEMO v2 §4.2`).
2. **Stage 2 (Faulty Release B):** `/healthz = 200`, `/readyz = 503` (`empty_policy_index`), `CASE-0042` → `503 SERVICE_NOT_READY` (zero degraded output served).
3. **Stage 3 (Restored Release A):** `rollback_triggered = True`, `/readyz = 200`, `CASE-0042` citations match Stage 1 identically (`PASSED`).

## Where It Fails & Anti-Patterns

1. **Untested Rollback Plans:** Discovering during a SEV-2 outage that the prior policy index was overwritten or deleted.
2. **Hiding Unverified Cloud Steps:** Always disclose clearly that local rollback tests verify in-process HTTP logic while Docker build and live load-balancer draining await enterprise CI.

## Hands-On Exercise

Inspect [`../deliverables/rollback-evidence.md`](../deliverables/rollback-evidence.md) and [`../deliverables/incident-runbook.md`](../deliverables/incident-runbook.md), then walk through the 5-step SEV-2 rollback procedure.
