# Module 05: Agent Layer & Agentic Workflows

- **Duration:** 14 hours (5h guided reading + 7h applied work & labs + 2h assessment)
- **Prerequisites:** [Module 04: Foundation Models to Production](../04-foundation-models-to-production/README.md) and [Module 02 approval boundary](../02-ai-systems-and-solution-architecture/deliverables/integration-contract.json).
- **Previous:** [Module 04](../04-foundation-models-to-production/README.md) | **Next:** [Module 06: Cloud Deployment & Production Engineering](../06-cloud-deployment-and-production/README.md)

## Measurable Learning Outcomes

1. Decide when a deterministic workflow outperforms an open-ended tool-selecting agent—and isolate which steps must stay deterministic.
2. Design typed ReAct tool contracts with input validation, retry limits, and terminal error handling.
3. Enforce strict cross-case state isolation so one customer's case can never read another customer's retained state.
4. Compare LangChain, LangGraph, AutoGen, and CrewAI against regulated enterprise requirements and implement an explicit state-graph workflow.
5. Implement a fail-closed human review gate bound to `(reviewer_id, case_id, draft_version, expires_at)` with idempotent execution.
6. Verify safe recovery after delayed tools, duplicate approvals, and worker restarts while logging redacted audit traces.

## Ordered Lesson Sequence

1. [L01 — Workflow or Agent](./lessons/01-workflow-or-agent.md)
2. [L02 — Planning and Tool Use](./lessons/02-planning-and-tools.md)
3. [L03 — State and Memory](./lessons/03-state-and-memory.md)
4. [L04 — Orchestration Frameworks](./lessons/04-orchestration-frameworks.md)
5. [L05 — Human Review](./lessons/05-human-review.md)
6. [L06 — Recovery and Evaluation](./lessons/06-recovery-and-evaluation.md)

## Labs, Code, Case Study & Assessment

- **Labs:** [Guided Lab](./labs/guided-lab.md) | [Independent Challenge](./labs/independent-challenge.md)
- **Code & Tests:** [`src/agent_workflow.py`](./src/agent_workflow.py) | [`tests/test_agent_workflow.py`](./tests/test_agent_workflow.py)
- **Case Study:** [Controlled Agentic Dispute Triage](./case-study.md)
- **Assessment (40 pts):** [Questions](./assessment/questions.md) | [Solutions & Rubric](./assessment/solutions.md)
- **Review & Sources:** [One-Page Revision](./revision.md) | [References](./references.md)

## Final Deliverables (`deliverables/`)

- [Deliverables Guide & Acceptance Checklist](./deliverables/README.md)
- [agent-state.md](./deliverables/agent-state.md) | [tool-contracts.json](./deliverables/tool-contracts.json) | [workflow-diagram.md](./deliverables/workflow-diagram.md) | [approval-policy.md](./deliverables/approval-policy.md) | [sample-traces.jsonl](./deliverables/sample-traces.jsonl) | [workflow-evaluation.csv](./deliverables/workflow-evaluation.csv)

*Outputs passed forward:* Executable agent workflow (`src/agent_workflow.py`) feeds [Module 06](../06-cloud-deployment-and-production/README.md).

## Completion Checklist

- [ ] Read L01–L06 and compared the four orchestration frameworks.
- [ ] Executed `python3 -m unittest discover -s modules/05-agentic-workflows/tests -p "test_*.py" -v` verifying approval, rejection, expiration, revision, replay, restart, and isolation paths.
- [ ] Scored at least 32/40 on the Module 05 assessment.
