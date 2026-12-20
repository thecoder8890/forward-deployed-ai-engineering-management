# Module 06 One-Page Revision

## Key Decisions

- **Separate `/healthz` from `/readyz`:** Liveness restarts stuck processes; readiness gates traffic on policy-index integrity (`503` fail-closed).
- **Version AI releases as an atomic bundle:** `release-manifest.json` locks code, prompt template, model ID, policy index version, and approval policy together.
- **Observe AI quality, not just HTTP 200s:** Track `abstentions_total`, latency, errors, and citation coverage linked by `X-Correlation-Id` with PII redaction.
- **Be honest about test boundaries:** Rehearse rollback locally via in-process HTTP tests; mark Docker/cloud IaC apply as untested until run in CI/cloud.

## Common Mistakes

1. Putting external DB/index checks into `/healthz` and triggering fleet-wide restart storms.
2. Rolling back application code while leaving a broken policy index or prompt config live.
3. Logging raw user prompts or dispute payloads containing emails, phone numbers, or PANs.
4. Claiming cloud or Docker deployment is verified without actually running it.

## Five Interview Questions & Concise Answers

1. **How is rolling back a GenAI service different from rolling back a Spring Boot REST service?**
   In addition to the application artifact, output behavior depends on the prompt template, model version, and retrieval index. You must version and revert all of them atomically via a release manifest.
2. **What happens if `/readyz` returns `503` during a rollout?**
   The load balancer/orchestrator stops routing new traffic to the faulty revision while keeping the previous healthy revision serving requests, preventing user-facing degradation.
3. **Why track abstention rate as a production SLO?**
   A sudden spike indicates a broken index or retrieval drift; a sudden drop near zero signals over-confident hallucinations on unanswerable cases.
4. **How do you debug a single analyst complaint without logging customer PII?**
   Propagate `X-Correlation-Id` from the API gateway through workflow and CRM logs, and run every log payload through a redaction filter before emission.
5. **When would you put a queue in front of an AI endpoint?**
   When multi-step tool calls or batch document processing can exceed synchronous gateway timeouts (15–30s) or require durable retries and backpressure control.
