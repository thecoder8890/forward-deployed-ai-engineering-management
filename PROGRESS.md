# Self-Study Progress & Verification Tracker

Track your progress through the 125-hour core curriculum (excluding the optional Python/SQL bridge).

## Core Modules (125 Hours Total)

| Phase | Module | Hours | Build Status | Local Automated Verification |
| :--- | :--- | :---: | :---: | :--- |
| Optional Bridge | [Python & SQL Bridge](./preparation/python-and-sql/README.md) | Optional | Complete | `test_bridge.py` (3 tests) |
| Phase 1 (24h) | [M01 — FDE Foundations & Client Solutioning](./modules/01-fde-foundations-and-client-solutioning/README.md) | 10h | Complete | Baseline arithmetic verified on `m01_tickets.csv` |
| Phase 1 (24h) | [M02 — AI System Engineering & Solution Architecture](./modules/02-ai-systems-and-solution-architecture/README.md) | 14h | Complete | `test_contract.py` (3 tests) |
| Phase 2 (40h) | [M03 — Data Layer Engineering](./modules/03-data-layer-engineering/README.md) | 12h | Complete | `test_pipeline.py` (3 tests; `30 = 24 + 3 + 3`) |
| Phase 2 (40h) | [M04 — Model Layer: Foundation Models to Production](./modules/04-foundation-models-to-production/README.md) | 14h | Complete | `test_rag.py` (5 tests; 24-case eval) |
| Phase 2 (40h) | [M05 — Agent Layer & Agentic Workflows](./modules/05-agentic-workflows/README.md) | 14h | Complete | `test_agent_workflow.py` (5 tests) |
| Phase 3 (24h) | [M06 — Cloud Deployment & Production Engineering](./modules/06-cloud-deployment-and-production/README.md) | 12h | Complete | `test_service.py` (4 tests) + `rollback_rehearsal.py` |
| Phase 3 (24h) | [M07 — AI Process Engineering & Project Planning](./modules/07-process-engineering-and-project-planning/README.md) | 12h | Complete | Capacity, backlog, 12-week client plan, `CR-01`, handoff |
| Phase 4 (22h) | [M08 — Costing, ROI & AI Economics](./modules/08-costing-roi-and-economics/README.md) | 10h | Complete | `test_calculator.py` (4 tests; `28.57%` ROI / Month-10 payback) |
| Phase 4 (22h) | [M09 — AI Security, Compliance & Governance](./modules/09-security-compliance-and-governance/README.md) | 12h | Complete | `test_security_controls.py` (4 tests) |
| Capstone (15h) | [M10 — End-to-End FDE Capstone](./modules/10-end-to-end-fde-capstone/README.md) | 15h | Complete | `shared/tools/run_demo.py` + `40/30/30` rubric |
| Repo Integrity | `shared/tools/validate_repo.py` | — | Complete | `test_validate_repo.py` (4 tests) + full repo check |

**Core Total:** `24h + 40h + 24h + 22h + 15h = 125h` (60 lessons across 10 modules).

## Untested Optional / External Steps (Explicitly Disclosed)

The following items are documented in the repository for real-world or enterprise CI use and were **not** executed in the local offline sandbox:

- **Primary Brochure PDF Verification:** The external S3 brochure URL was inaccessible during offline authoring; module mapping is recorded as `verification_pending` in `CURRICULUM-MAP.md` and `SOURCES.md`.
- **PySpark Runtime (`M03 src/pyspark_pipeline.py`):** Local PySpark execution requires installing `pyspark` and configuring `JAVA_HOME`.
- **Docker Build/Run (`M06 Dockerfile`):** Docker daemon is not installed in the verification environment; HTTP routing and rollback were verified via in-process Python tests (`dispatch_http`).
- **Cloud IaC (`M06 infra/main.tf`):** Static HCL only; no paid cloud resources were provisioned or `terraform apply` executed.
- **Live LLM APIs & External DPO Legal Sign-Off (`CTL-07`):** Core demo runs deterministically offline without API keys; formal Legal/DPO compliance sign-off is required before live customer PII.
