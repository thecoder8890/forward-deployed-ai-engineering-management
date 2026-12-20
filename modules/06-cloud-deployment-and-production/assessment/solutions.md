# Module 06 Assessment Solutions & Rubric

## Part A — Multiple Choice Answers (8 points)

1. **A** — Liveness restarts hung processes; readiness stops traffic routing while keeping the container alive to recover. (B, C, D misstate Kubernetes/Actuator probe semantics.)
2. **B** — AI behavior depends on code + prompts + model + policy index; reverting code alone leaves external index/prompt drift intact.
3. **B** — Abstention rate directly measures retrieval/grounding health even when HTTP 200 is returned.
4. **B** — Least-privilege container execution limits privilege escalation if the runtime is compromised.
5. **B** — Long-running workflows exceed synchronous gateway timeouts and benefit from durable queue retries.
6. **B** — Correlation IDs tie distributed logs together safely without copying customer PII into log lines.
7. **C** — Secrets belong in a secret manager (Secrets Manager / Key Vault / GCP Secret Manager), never in Git.
8. **B** — Never report untested commands as passed; separate verified local evidence from manual/cloud steps.

## Part B — Scenario Model Answers (12 points)

9. **(4 pts)** Wiring an external dependency into `/healthz` causes orchestrators to kill and restart healthy pods in a crash-loop (`CrashLoopBackOff`), compounding load on the recovering policy store. Moving the dependency check to `/readyz` keeps pods alive while pausing incoming traffic until the index recovers.
10. **(4 pts)** Risks: (1) Customer emails, PANs, or phone numbers are copied into persistent centralized logs with broad engineering access; (2) Violates data minimization and audit retention policies. Fix: Log only structured metadata via `runtime.log_event()` passed through `redact_dict()`, preserving `X-Correlation-Id` for traceability.
11. **(4 pts)** A Git commit SHA only pins source code. In AI systems, changing the prompt template, upstream model snapshot, policy index chunks, or approval rules changes user-facing outputs without touching Python code. Bundling all five in `release-manifest.json` makes rollbacks deterministic.

## Part C — Practical Task Rubric (20 points)

| Criterion | Points | Pass Standard |
| :--- | :---: | :--- |
| Automated rehearsal execution | 6 | `rollback_rehearsal.py` exits 0 and writes `rollback-evidence.md` |
| Fail-closed readiness check | 6 | Non-empty chunks with invalid `index_integrity` still return `503` on `/readyz` and `/v1/disputes/analyze` |
| Atomic rollback verification | 4 | Restored Release A matches Stage 1 citations (`POL-DEMO v2 §4.2`) |
| Honest scope disclosure | 4 | Clearly separates verified local tests from untested Docker/cloud steps |

## Remediation Map

- **Missed Q1, Q5, Q9:** Re-read L01 and L02 (`01-api-design.md`, `02-containers-and-health.md`).
- **Missed Q2, Q7, Q11:** Re-read L03 and L04 (`03-cloud-architecture.md`, `04-delivery-pipeline.md`).
- **Missed Q3, Q6, Q10:** Re-read L05 (`05-monitoring-and-observability.md`).
- **Missed Q4, Q8, Part C:** Re-read L06 (`06-rollback-and-recovery.md`) and re-run the Guided Lab.
