# Module 04: Model Layer: Foundation Models to Production

- **Duration:** 14 hours (5h guided reading + 7h applied work & labs + 2h assessment)
- **Prerequisites:** [Module 03: Data Layer Engineering](../03-data-layer-engineering/README.md) (`shared/data/policy_chunks.json`).
- **Previous:** [Module 03](../03-data-layer-engineering/README.md) | **Next:** [Module 05: Agent Layer & Agentic Workflows](../05-agentic-workflows/README.md)

## Measurable Learning Outcomes

1. Explain tokenization, context limits, decoding parameters, and why structured JSON validation is mandatory for enterprise backends.
2. Benchmark candidate models across quality, latency, cost, and residency constraints when no single model dominates.
3. Implement and compare a simple lexical baseline against a date-filtered, section-aware RAG pipeline—separating retrieval failures from generation failures.
4. Version prompts and response schemas, blocking malformed or uncited outputs before they reach the CRM.
5. Compute retrieval recall@k (macro vs. pooled), citation correctness, appropriate abstention, p95 latency, and cost per request on a 24-case held-out set.
6. Diagnose policy drift, stale indexes, and input-mix drift with concrete alert and rollback triggers.

## Ordered Lesson Sequence

1. [L01 — Foundation Models](./lessons/01-foundation-models.md)
2. [L02 — Model Selection](./lessons/02-model-selection.md)
3. [L03 — Retrieval and Ranking](./lessons/03-retrieval-and-ranking.md)
4. [L04 — Production Prompts](./lessons/04-production-prompts.md)
5. [L05 — Evaluation Metrics](./lessons/05-evaluation-metrics.md)
6. [L06 — Drift and Ongoing Quality](./lessons/06-drift-and-quality.md)

## Labs, Code, Case Study & Assessment

- **Shared Inputs:** [`shared/data/policy_chunks.json`](../../shared/data/policy_chunks.json), [`shared/data/m04_eval_set.jsonl`](../../shared/data/m04_eval_set.jsonl)
- **Labs:** [Guided Lab](./labs/guided-lab.md) | [Independent Challenge](./labs/independent-challenge.md)
- **Code & Tests:** [`src/rag_pipeline.py`](./src/rag_pipeline.py) | [`src/eval_runner.py`](./src/eval_runner.py) | [`tests/test_rag.py`](./tests/test_rag.py)
- **Case Study:** [Separating Retrieval vs. Generation Failures](./case-study.md)
- **Assessment (40 pts):** [Questions](./assessment/questions.md) | [Solutions & Rubric](./assessment/solutions.md)
- **Review & Sources:** [One-Page Revision](./revision.md) | [References](./references.md)

## Final Deliverables (`deliverables/`)

- [Deliverables Guide & Acceptance Checklist](./deliverables/README.md)
- [evaluation-set.jsonl](./deliverables/evaluation-set.jsonl) | [evaluation-guide.md](./deliverables/evaluation-guide.md) | [model-card.md](./deliverables/model-card.md) | [prompt-history.md](./deliverables/prompt-history.md) | [benchmark.csv](./deliverables/benchmark.csv) | [error-analysis.md](./deliverables/error-analysis.md)

*Outputs passed forward:* Response schema, retrieval engine, and evaluation runner feed [Module 05](../05-agentic-workflows/README.md) and [Module 06](../06-cloud-deployment-and-production/README.md).

## Completion Checklist

- [ ] Read L01–L06 and verified the macro (`0.50`) vs. pooled (`2/6`) recall hand check.
- [ ] Executed `python3 modules/04-foundation-models-to-production/src/eval_runner.py` and inspected `deliverables/benchmark.csv`.
- [ ] Ran `python3 -m unittest discover -s modules/04-foundation-models-to-production/tests -p "test_*.py" -v`.
- [ ] Scored at least 32/40 on the Module 04 assessment.
