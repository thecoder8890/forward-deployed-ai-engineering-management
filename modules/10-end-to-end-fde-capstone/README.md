# Module 10: End-to-End FDE Capstone

- **Duration:** 15 hours (3h guided reading + 9h end-to-end integration & rehearsal + 3h assessment & viva)
- **Prerequisites:** [Modules 01–09](../../README.md) (or independent start using `shared/data/` fixtures and `shared/tools/run_demo.py`).
- **Previous:** [Module 09: AI Security, Compliance & Governance](../09-security-compliance-and-governance/README.md) | **Next:** [Repository Progress Tracker](../../PROGRESS.md)

## Capstone Grading Weights (100 Points Total)

| Dimension | Weight | Sub-Criteria Breakdown |
| :--- | :---: | :--- |
| **Technical Delivery** | **40** | End-to-end integration (12), Evaluation rigor (10), Reliability & rollback (8), Approval & access controls (6), Reproducibility (4) |
| **Client Communication** | **30** | Problem framing (8), Architecture trade-offs (6), Live demo execution (6), Objection handling (5), Clear decision request (5) |
| **Economic Case** | **30** | Transparent assumptions (8), Calculation accuracy (8), Scenario sensitivity (6), Capacity vs. cash discipline (4), Go/No-Go recommendation (4) |
| **Total** | **100** | Passing threshold: **80 / 100** (with ≥ 70% in each dimension) |

## Ordered Lesson Sequence

1. [L01 — Client Kickoff & Evidence Assembly](./lessons/01-client-kickoff.md)
2. [L02 — End-to-End Integration Architecture](./lessons/02-end-to-end-integration.md)
3. [L03 — Live Demo Engineering & Failure Recovery](./lessons/03-live-demo-engineering.md)
4. [L04 — Executive Storytelling & Trade-Off Framing](./lessons/04-executive-storytelling.md)
5. [L05 — Defending Objections & Technical Viva](./lessons/05-objections-and-viva.md)
6. [L06 — Executive Presentation & Scale Decision](./lessons/06-executive-presentation.md)

## Labs, Demo Runner, Case Study & Assessment

- **End-to-End Demo Runner:** [`shared/tools/run_demo.py`](../../shared/tools/run_demo.py)
- **Labs:** [Guided Lab](./labs/guided-lab.md) | [Independent Challenge](./labs/independent-challenge.md)
- **Case Study:** [Meridian Retail Bank — Executive Steering Committee Readout](./case-study.md)
- **Assessment (100-pt Rubric + Formative Checks):** [Questions & Rubric](./assessment/questions.md) | [Solutions & Sample Scored Submission](./assessment/solutions.md)
- **Review & Sources:** [One-Page Revision](./revision.md) | [References](./references.md)

## Final Deliverables (`deliverables/`)

- [Deliverables Guide & Acceptance Checklist](./deliverables/README.md)
- [client-brief.md](./deliverables/client-brief.md) | [demo-script.md](./deliverables/demo-script.md) | [evidence-index.md](./deliverables/evidence-index.md) | [executive-summary.md](./deliverables/executive-summary.md) | [pitch-outline.md](./deliverables/pitch-outline.md) | [viva.md](./deliverables/viva.md) | [scorecard.csv](./deliverables/scorecard.csv) | [final-recommendation.md](./deliverables/final-recommendation.md)

## Completion Checklist

- [ ] Read L01–L06 and traced every earlier module's artifact in `deliverables/evidence-index.md`.
- [ ] Ran `python3 shared/tools/run_demo.py` and verified all 6 end-to-end pipeline stages pass offline.
- [ ] Rehearsed the 10-minute executive demo using `deliverables/demo-script.md` and `deliverables/viva.md`.
- [ ] Self-scored against `deliverables/scorecard.csv` (≥ 80/100).
