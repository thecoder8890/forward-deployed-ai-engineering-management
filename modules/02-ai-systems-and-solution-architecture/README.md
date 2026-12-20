# Module 02: AI System Engineering & Solution Architecture

- **Duration:** 14 hours (5h guided reading + 7h applied work & labs + 2h assessment)
- **Prerequisites:** [Module 01: FDE Foundations & Client Solutioning](../01-fde-foundations-and-client-solutioning/README.md) (uses `MET-01..04` and scope exclusions).
- **Previous:** [Module 01](../01-fde-foundations-and-client-solutioning/README.md) | **Next:** [Module 03: Data Layer Engineering](../03-data-layer-engineering/README.md)

## Measurable Learning Outcomes

1. Convert an engagement charter into testable functional requirements, SLOs, and trust boundaries.
2. Compare deterministic rules, keyword search, RAG, and fine-tuning under frequent policy updates.
3. Design dual-path RAG architectures (ingestion vs. query) with explicit citation verification and abstention.
4. Plan a leak-free fine-tuning lifecycle and justify when *not* to fine-tune.
5. Specify resilient enterprise CRM/ERP integration contracts (correlation IDs, idempotency, timeouts, fallback).
6. Score build/buy/adapt options with weighted sensitivity analysis and document the outcome in an ADR.

## Ordered Lesson Sequence

1. [L01 — Translate Requirements into a Design](./lessons/01-requirements-to-design.md)
2. [L02 — Decide Where AI Helps](./lessons/02-where-ai-helps.md)
3. [L03 — RAG Architecture](./lessons/03-rag-architecture.md)
4. [L04 — Fine-Tuning Lifecycle](./lessons/04-fine-tuning-lifecycle.md)
5. [L05 — Enterprise Integration](./lessons/05-enterprise-integration.md)
6. [L06 — Build, Buy, or Adapt](./lessons/06-build-buy-adapt.md)

## Labs, Code, Case Study & Assessment

- **Labs:** [Guided Lab](./labs/guided-lab.md) | [Independent Challenge](./labs/independent-challenge.md) | [Blank ADR Template](./labs/template-adr.md) | [Completed ADR Example](./labs/completed-adr.md)
- **Code & Tests:** [`src/validate_contract.py`](./src/validate_contract.py) | [`tests/test_contract.py`](./tests/test_contract.py)
- **Case Study:** [Regulated Banking AI Architecture](./case-study.md)
- **Assessment (40 pts):** [Questions](./assessment/questions.md) | [Solutions & Rubric](./assessment/solutions.md)
- **Review & Sources:** [One-Page Revision](./revision.md) | [References](./references.md)

## Final Deliverables (`deliverables/`)

- [Deliverables Guide & Acceptance Checklist](./deliverables/README.md)
- [system-context.md](./deliverables/system-context.md) | [component-design.md](./deliverables/component-design.md) | [request-sequences.md](./deliverables/request-sequences.md)
- [integration-contract.json](./deliverables/integration-contract.json) | [option-matrix.csv](./deliverables/option-matrix.csv) | [adr-001.md](./deliverables/adr-001.md)

*Outputs passed forward:* Stable policy/document IDs feed [Module 03](../03-data-layer-engineering/README.md); approval boundary and CRM contract feed [Module 05](../05-agentic-workflows/README.md).

## Completion Checklist

- [ ] Read L01–L06 and completed every end-of-lesson exercise.
- [ ] Validated sample `CASE-0042` and `CASE-0043` payloads via `python3 -m unittest discover -s modules/02-ai-systems-and-solution-architecture/tests -p "test_*.py" -v`.
- [ ] Traced happy path, missing policy, and CRM 503 outage end-to-end in `deliverables/request-sequences.md`.
- [ ] Scored at least 32/40 on the Module 02 assessment.
