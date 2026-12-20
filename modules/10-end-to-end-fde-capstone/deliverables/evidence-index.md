# Capstone Evidence Index (Modules 01–09)

| Module | Claim / Proof Point | Verifiable Artifact Path | Verification Method |
| :---: | :--- | :--- | :--- |
| M01 | Baseline `18.42 min` active touch, `33.33%` escalations, `16.67%` unsupported recs | `shared/data/m01_tickets.csv`, `modules/01-fde-foundations-and-client-solutioning/deliverables/problem-statement.md` | Arithmetic verified on `n=12` |
| M02 | RAG + HITL architecture & mock CRM contract | `modules/02-ai-systems-and-solution-architecture/deliverables/adr-001.md`, `tests/test_contract.py` | 3/3 `unittest` passing |
| M03 | Exact row reconciliation (`30 = 24 + 3 + 3`), zero PII emails, v1/v2 retention | `modules/03-data-layer-engineering/src/pipeline.py`, `tests/test_pipeline.py` | 3/3 `unittest` passing |
| M04 | `100%` recall@3, `94.44%` citation correctness, `100%` abstention, `0` forbidden violations | `modules/04-foundation-models-to-production/src/eval_runner.py`, `tests/test_rag.py` | 5/5 `unittest` passing |
| M05 | Tenant isolation, idempotent CRM write, draft invalidation, checkpoint recovery | `modules/05-agentic-workflows/src/agent_workflow.py`, `tests/test_agent_workflow.py` | 5/5 `unittest` passing |
| M06 | Release A (`200`) → faulty Release B (`503`) → restored Release A (`200`), PII log redaction | `modules/06-cloud-deployment-and-production/src/rollback_rehearsal.py`, `tests/test_service.py` | 4/4 `unittest` passing |
| M07 | 12-week client plan, SME capacity check, `CR-01` deferral, reverse-shadowing handoff | `modules/07-process-engineering-and-project-planning/deliverables/twelve-week-plan.md`, `capacity.csv` | Structured planning review |
| M08 | Month-10/12 payback, `28.57%` / `21.43%` 18-mo ROI, `-45.36%` Conservative downside | `modules/08-costing-roi-and-economics/deliverables/calculator.py`, `tests/test_calculator.py` | 4/4 `unittest` passing |
| M09 | PII redaction, prompt-injection quarantine, RBAC/SoD, fail-closed approval | `modules/09-security-compliance-and-governance/src/security_controls.py`, `tests/test_security_controls.py` | 4/4 `unittest` passing |
| M10 | Full end-to-end offline integration | `shared/tools/run_demo.py` | Single-command deterministic run |
