# L02: Containers and Health Probes

**Client decision:** During a deployment, the container process is running, but the policy index file failed to mount. If Kubernetes/ECS only checks TCP port 8080, it routes live analyst traffic to a broken pod! You must separate **liveness** from **readiness**.

## Prerequisites & Glossary
- Completed [L01](./01-api-design.md).

## Liveness (`/healthz`) vs. Readiness (`/readyz`)

| Probe | Endpoint | Checks | Action on Failure |
|---|---|---|---|
| **Liveness** | `GET /healthz` | Process event loop is responsive (`200 OK`) | Orchestrator restarts container |
| **Readiness** | `GET /readyz` | Policy index loaded, `POL-DEMO` present, schema version matches (`200 OK` vs `503`) | Orchestrator removes pod from load balancer **without** killing it |

**Key proof in `tests/test_service.py`:** When `chunks` is empty or corrupted, `/healthz` still returns `200 OK` (`alive: true`), while `/readyz` returns `503 Service Unavailable` (`ready: false, reason: "policy_index_unavailable"`).

## Minimal Container Packaging
See [`Dockerfile`](../Dockerfile): uses `python:3.13-slim`, runs as a non-root user (`appuser`), copies only required source and read-only policy artifacts, and declares a `HEALTHCHECK` against `/healthz`. *(Note: Docker execution is marked untested locally when Docker Desktop is not installed.)*

## Independent Exercise
Explain why restarting a container on a `/readyz` failure (caused by an upstream CRM outage) can trigger a cascading crash loop. Check [assessment/solutions.md](../assessment/solutions.md).
