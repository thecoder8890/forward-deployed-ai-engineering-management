# Module 06 Assessment (40 Points)

- **Passing Threshold:** 32 / 40 (80%)
- **Breakdown:** 8 MCQs (8 pts) + 3 Scenario Questions (12 pts) + 1 Practical Task (20 pts)

---

## Part A — Multiple Choice (1 point each, 8 points total)

1. **Why must `/healthz` and `/readyz` be separate endpoints in an AI service?**
   - A. `/healthz` triggers container restart on process deadlock, while `/readyz` removes the instance from load-balancer rotation when dependencies (like the policy index) are unavailable.
   - B. `/readyz` is only used during local development and disabled in production.
   - C. `/healthz` verifies LLM accuracy while `/readyz` checks CPU usage.
   - D. Kubernetes requires both endpoints to return identical JSON payloads.

2. **An analyst reports wrong policy citations after a release. The team reverts the container image to the previous Git tag, yet wrong citations persist. What is the most likely cause?**
   - A. The container ran as root.
   - B. The policy index or prompt config was stored externally and was not rolled back atomically with the code.
   - C. `X-Correlation-Id` was missing from the HTTP header.
   - D. `/metrics` was not scraped by Prometheus.

3. **Which signal best detects a silent retrieval failure where HTTP status codes remain `200 OK`?**
   - A. Container memory usage.
   - B. A sudden spike in `abstentions_total / requests_total` (e.g., from 20% to 75%).
   - C. Total number of `/healthz` calls.
   - D. Terraform state file size.

4. **Why should `Dockerfile` run the service as a non-root user (`USER appuser`)?**
   - A. It makes Python imports faster.
   - B. It reduces blast radius if an attacker exploits an application vulnerability inside the container.
   - C. It allows binding to privileged port 80 without capabilities.
   - D. It automatically encrypts environment variables.

5. **When should a dispute-analysis endpoint switch from synchronous HTTP to an asynchronous queue (e.g., Kafka/SQS)?**
   - A. Whenever a request takes 20 ms.
   - B. When multi-step agent or batch processing exceeds API gateway timeouts (e.g., > 15–30 seconds) or requires durable retries.
   - C. Only when using Java instead of Python.
   - D. Never; AI endpoints must always be synchronous.

6. **What is the primary purpose of propagating `X-Correlation-Id` across API gateway, AI service, and CRM tool calls?**
   - A. To authenticate the reviewer's identity.
   - B. To stitch together logs, traces, and metrics for a single analyst request without logging raw PII.
   - C. To cache LLM responses across different customers.
   - D. To replace idempotency keys on write calls.

7. **Which item must NEVER be committed into a Terraform repository or `release-manifest.json`?**
   - A. Model identifier strings.
   - B. Policy index version hashes.
   - C. Raw API keys, database passwords, or cloud access secrets.
   - D. Target region names.

8. **If an organization has no Docker daemon in its restricted CI sandbox, what is the honest engineering practice?**
   - A. Mark `docker build` as passed anyway because the `Dockerfile` looks valid.
   - B. Run in-process HTTP and rollback tests locally, and explicitly record Docker build and cloud `terraform apply` as untested locally.
   - C. Delete the `Dockerfile` from the repository.
   - D. Embed hardcoded cloud credentials to run remote builds automatically.

---

## Part B — Scenario Questions (4 points each, 12 points total)

9. **Readiness Flap vs. Liveness Restart:** During a transient 20-second policy store outage, an engineer wires the policy index check into `/healthz`. Explain what happens to the container fleet and how separating `/healthz` and `/readyz` fixes it.
10. **PII Leakage in Logs:** A developer adds `print(request_body)` to debug a 400 error on `/v1/disputes/analyze`. Identify two compliance/security risks this introduces and the exact code-level fix used in `src/service.py`.
11. **Multi-Artifact Release Drift:** Explain why an AI release manifest needs five versioned fields (code, prompt, model, policy index, approval policy) rather than a single Git commit SHA.

---

## Part C — Practical Task (20 points)

Run `python3 modules/06-cloud-deployment-and-production/src/rollback_rehearsal.py` and `tests/test_service.py`, then inspect `deliverables/rollback-evidence.md` and `deliverables/release-manifest.json`. Add a second failure mode (e.g., `index_integrity = "signature_invalid"` with non-empty chunks) and verify `/readyz` returns `503` and triggers rollback. See [solutions.md](./solutions.md) for the scoring rubric.
