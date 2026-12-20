# Module 06: Cloud Deployment & Production Engineering

- **Duration:** 12 hours (4h guided reading + 6h applied work & labs + 2h assessment)
- **Prerequisites:** [Module 05: Agent Layer & Agentic Workflows](../05-agentic-workflows/README.md).
- **Previous:** [Module 05](../05-agentic-workflows/README.md) | **Next:** [Module 07: AI Process Engineering & Project Planning](../07-process-engineering-and-project-planning/README.md)

## Measurable Learning Outcomes

1. Expose the dispute workflow via an HTTP/FastAPI service with stable error contracts and synchronous vs. queued execution guidance.
2. Package the service in a minimal container and separate liveness (`/healthz`) from readiness (`/readyz`).
3. Map compute, storage, model serving, secrets, identity, and observability across AWS, Azure, and GCP, and author minimal Terraform IaC without provisioning paid resources.
4. Track code, prompt, model, configuration, and policy index versions together in a single release manifest.
5. Emit structured, PII-redacted JSON logs and metrics linked by `X-Correlation-Id`.
6. Execute an automated local deployment rollback rehearsal (`Release A → faulty Release B → restore Release A`) and document which cloud/Docker steps remain untested locally.

## Ordered Lesson Sequence

1. [L01 — API Design](./lessons/01-api-design.md)
2. [L02 — Containers and Health Probes](./lessons/02-containers-and-health.md)
3. [L03 — Cloud Architecture & IaC](./lessons/03-cloud-architecture.md)
4. [L04 — Delivery Pipeline & Release Manifests](./lessons/04-delivery-pipeline.md)
5. [L05 — Monitoring and Observability](./lessons/05-monitoring-and-observability.md)
6. [L06 — Rollback and Recovery](./lessons/06-rollback-and-recovery.md)

## Labs, Code, Case Study & Assessment

- **Labs:** [Guided Lab](./labs/guided-lab.md) | [Independent Challenge](./labs/independent-challenge.md)
- **Code, Container & IaC:** [`src/service.py`](./src/service.py) | [`src/rollback_rehearsal.py`](./src/rollback_rehearsal.py) | [`tests/test_service.py`](./tests/test_service.py) | [`Dockerfile`](./Dockerfile) | [`infra/main.tf`](./infra/main.tf)
- **Case Study:** [Zero-Downtime Rollback Under Broken Policy Index](./case-study.md)
- **Assessment (40 pts):** [Questions](./assessment/questions.md) | [Solutions & Rubric](./assessment/solutions.md)
- **Review & Sources:** [One-Page Revision](./revision.md) | [References](./references.md)

## Final Deliverables (`deliverables/`)

- [Deliverables Guide & Acceptance Checklist](./deliverables/README.md)
- [deployment-guide.md](./deliverables/deployment-guide.md) | [release-manifest.json](./deliverables/release-manifest.json) | [monitoring-guide.md](./deliverables/monitoring-guide.md) | [rollback-evidence.md](./deliverables/rollback-evidence.md) | [incident-runbook.md](./deliverables/incident-runbook.md)

*Outputs passed forward:* Operational checks feed [Module 07](../07-process-engineering-and-project-planning/README.md); hosting/compute assumptions feed [Module 08](../08-costing-roi-and-economics/README.md).

## Completion Checklist

- [ ] Read L01–L06 and verified why reverting app code alone can fail to restore prior answers.
- [ ] Ran `python3 modules/06-cloud-deployment-and-production/src/rollback_rehearsal.py` and inspected `deliverables/rollback-evidence.md`.
- [ ] Ran `python3 -m unittest discover -s modules/06-cloud-deployment-and-production/tests -p "test_*.py" -v`.
- [ ] Scored at least 32/40 on the Module 06 assessment.
