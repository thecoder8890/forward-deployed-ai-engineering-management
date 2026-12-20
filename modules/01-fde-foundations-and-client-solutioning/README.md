# Module 01: FDE Foundations & Client Solutioning

- **Duration:** 10 hours (4h guided reading + 4h applied work & labs + 2h assessment)
- **Prerequisites:** Familiarity with enterprise software delivery (Java/Spring Boot/REST/SQL or equivalent). Optional: [Python & SQL Bridge](../../preparation/python-and-sql/README.md).
- **Previous:** [Repository Home](../../README.md) | **Next:** [Module 02: AI System Engineering & Solution Architecture](../02-ai-systems-and-solution-architecture/README.md)

## Measurable Learning Outcomes

By the end of this module, you will be able to:
1. Distinguish the Forward Deployed Engineer (FDE) decision boundary from Product Manager, Software Engineer, Data Scientist, and Operations Lead roles on a live support workflow.
2. Build an influence/interest matrix and RACI decision-rights map that resolves sponsor speed vs. compliance rigor conflicts.
3. Conduct structured discovery interviews that separate verified evidence from assumptions and constraints.
4. Decompose end-to-end ticket handling into wait time, active touch time, handoffs, and rework—and evaluate non-AI fixes before proposing AI.
5. Define auditable baseline metrics (population, numerator, denominator, window, owner) and detect mix-shift distortion (Simpson's paradox).
6. Produce a signed one-page engagement charter with explicit scope exclusions, guardrails, and stop criteria.

## Ordered Lesson Sequence

1. [L01 — The Forward Deployed Role](./lessons/01-forward-deployed-role.md)
2. [L02 — Stakeholders and Decision Rights](./lessons/02-stakeholder-mapping.md)
3. [L03 — Discovery Interviews](./lessons/03-discovery-interviews.md)
4. [L04 — Process and Root Cause](./lessons/04-process-and-root-cause.md)
5. [L05 — Baselines and Outcomes](./lessons/05-baselines-and-outcomes.md)
6. [L06 — Scope and Acceptance](./lessons/06-scope-and-acceptance.md)

## Labs, Case Study & Assessment

- **Shared Inputs:** [`shared/data/m01_tickets.csv`](../../shared/data/m01_tickets.csv), [`shared/data/cases.json`](../../shared/data/cases.json)
- **Labs:** [Guided Lab](./labs/guided-lab.md) | [Independent Challenge](./labs/independent-challenge.md) | [Blank Charter Template](./labs/template-charter.md) | [Completed Example](./labs/completed-charter.md)
- **Case Study:** [Client Discovery Case Study](./case-study.md)
- **Assessment (40 pts):** [Questions](./assessment/questions.md) | [Solutions & Rubric](./assessment/solutions.md)
- **Review & Sources:** [One-Page Revision](./revision.md) | [References](./references.md)

## Final Deliverables (`deliverables/`)

- [Deliverables Guide & Acceptance Checklist](./deliverables/README.md)
- [problem-statement.md](./deliverables/problem-statement.md)
- [stakeholder-map.csv](./deliverables/stakeholder-map.csv)
- [metric-dictionary.csv](./deliverables/metric-dictionary.csv)
- [discovery-decisions.md](./deliverables/discovery-decisions.md)

*Outputs passed forward:* Metric IDs (`MET-01`..`MET-04`) and scope exclusions feed [Module 02](../02-ai-systems-and-solution-architecture/README.md) and [Module 08](../08-costing-roi-and-economics/README.md).

## Completion Checklist

- [ ] Read L01–L06 and completed every end-of-lesson exercise.
- [ ] Calculated baseline metrics from all 12 records in `shared/data/m01_tickets.csv` (handling missing timestamp, reopened tickets, and interrupted work).
- [ ] Verified that a second team can recompute every metric in `deliverables/metric-dictionary.csv` and identify who approves the pilot.
- [ ] Scored at least 32/40 on the Module 01 assessment.
