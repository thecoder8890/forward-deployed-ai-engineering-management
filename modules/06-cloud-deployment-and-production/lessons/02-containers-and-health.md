# L02 — Containers, Non-Root Packaging & Liveness vs. Readiness Probes

## Client Decision

During a policy index refresh, `policy_chunks.json` is briefly missing or fails checksum verification. If you wire the index check into `/healthz`, Kubernetes/ECS restarts every healthy container in a crash loop. How do you package a minimal container and separate **liveness** from **readiness**?

## Terminology & First Principles

- **Liveness Probe (`GET /healthz`):** Answers *"Is the Python process alive and not deadlocked?"* Only fails if the container itself must be killed and restarted.
- **Readiness Probe (`GET /readyz`):** Answers *"Is this instance ready to serve traffic right now?"* Verifies `release_id`, non-empty `policy_chunks`, and `index_integrity == "verified"`. Returns `503 Service Unavailable` on failure so the load balancer drains traffic without killing the pod!
- **Minimal Non-Root Container (`Dockerfile`):** Uses `python:3.12-slim`, copies only runtime files (zero `.env` secrets or dev caches), and drops privileges via `USER appuser`.

*Java / Spring Boot Parallel:* Direct equivalent of Spring Boot Actuator's `/actuator/health/liveness` (`LivenessState`) vs. `/actuator/health/readiness` (`ReadinessState`).

### Liveness vs. Readiness Traffic-Gating Architecture

```mermaid
flowchart TD
    LB["Load Balancer / Orchestrator"] --> H{"GET /healthz<br/>(Liveness Probe)"}
    LB --> R{"GET /readyz<br/>(Readiness Probe)"}
    H -->|"200 alive"| OKH["Keep Container Running"]
    H -->|"Timeout / 5xx"| KILL["Restart Container"]
    R -->|"200 ready (index_integrity=verified)"| ROUTE["Route Live Analyst Traffic<br/>to /v1/disputes/analyze"]
    R -->|"503 not ready (corrupt/empty index)"| DRAIN["Remove from Rotation (NO Restart)<br/>Fail Closed + Trigger Rollback"]
```

## Worked Example — Faulty Release B Behavior (`src/rollback_rehearsal.py`)

- **Release B State:** Process starts cleanly, so `/healthz` returns `200 alive`. However, its policy index is empty and `index_integrity == "checksum_mismatch"`.
- **Probe Result:** `/readyz` returns `503` (`reason: "empty_policy_index"`), and any direct `POST /v1/disputes/analyze` fails closed with `503 SERVICE_NOT_READY`.
- **Honest Verification Boundary:** Because Docker is not installed in the local sandbox, `Dockerfile` is validated statically and marked untested locally in `deliverables/deployment-guide.md`; all probe semantics are verified live via `tests/test_service.py`.

## Where It Fails & Anti-Patterns

1. **Checking External Databases or Policy Stores Inside `/healthz`:** Triggers fleet-wide `CrashLoopBackOff` storms during transient network blips.
2. **Running Containers as `root`:** Expands blast radius if an RCE or dependency vulnerability is ever exploited.

## Hands-On Exercise

Inspect [`../Dockerfile`](../Dockerfile) and [`../deliverables/deployment-guide.md`](../deliverables/deployment-guide.md), noting how the `HEALTHCHECK` invokes `http.client.HTTPConnection` cleanly without requiring `curl` inside the slim image.
