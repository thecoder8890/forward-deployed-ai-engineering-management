# Module 03: Data Layer Engineering

- **Duration:** 12 hours (4h guided reading + 6h applied work & labs + 2h assessment)
- **Prerequisites:** [Module 02: AI System Engineering & Solution Architecture](../02-ai-systems-and-solution-architecture/README.md).
- **Previous:** [Module 02](../02-ai-systems-and-solution-architecture/README.md) | **Next:** [Module 04: Model Layer: Foundation Models to Production](../04-foundation-models-to-production/README.md)

## Measurable Learning Outcomes

1. Design safe relational joins across cases, transactions, and policy metadata without fan-out row multiplication.
2. Implement an idempotent Python ETL pipeline that strips PII, validates schemas, quarantines malformed rows, and reconciles `input = accepted + duplicates + rejected`.
3. Explain PySpark lazy evaluation, shuffles, and skew—and know when distributed Spark adds unnecessary overhead vs. local Python.
4. Track row-level lineage (source file, row number, transformation version, content fingerprint, policy effective date).
5. Compare fixed-length vs. section-based chunking quantitatively and detect split policy exceptions.
6. Compute 2D cosine similarity by hand and apply effective-date metadata filters before retrieval ranking.

## Ordered Lesson Sequence

1. [L01 — Data Sources and Contracts](./lessons/01-data-sources-and-contracts.md)
2. [L02 — Python ETL and ELT](./lessons/02-python-etl-and-elt.md)
3. [L03 — PySpark Pipelines](./lessons/03-pyspark-pipelines.md)
4. [L04 — Quality and Lineage](./lessons/04-quality-and-lineage.md)
5. [L05 — Chunking Strategies](./lessons/05-chunking-strategies.md)
6. [L06 — Embeddings and Retrieval](./lessons/06-embeddings-and-retrieval.md)

## Labs, Code, Case Study & Assessment

- **Shared Inputs:** [`shared/data/m03_events.csv`](../../shared/data/m03_events.csv) (30 rows), [`shared/data/policies.json`](../../shared/data/policies.json)
- **Labs:** [Guided Lab](./labs/guided-lab.md) | [Independent Challenge](./labs/independent-challenge.md)
- **Code & Tests:** [`src/pipeline.py`](./src/pipeline.py) | [`src/pyspark_pipeline.py`](./src/pyspark_pipeline.py) | [`tests/test_pipeline.py`](./tests/test_pipeline.py)
- **Case Study:** [Healthcare De-Identification & Automotive Search Cases](./case-study.md)
- **Assessment (40 pts):** [Questions](./assessment/questions.md) | [Solutions & Rubric](./assessment/solutions.md)
- **Review & Sources:** [One-Page Revision](./revision.md) | [References](./references.md)

## Final Deliverables (`deliverables/`)

- [Deliverables Guide & Acceptance Checklist](./deliverables/README.md)
- [data-dictionary.md](./deliverables/data-dictionary.md) | [quality-report.json](./deliverables/quality-report.json) | [lineage.csv](./deliverables/lineage.csv) | [chunk-comparison.csv](./deliverables/chunk-comparison.csv) | [pipeline-runbook.md](./deliverables/pipeline-runbook.md)

*Outputs passed forward:* Reproducible versioned chunk index (`shared/data/policy_chunks.json`) feeds [Module 04](../04-foundation-models-to-production/README.md).

## Completion Checklist

- [ ] Read L01–L06 and verified 2D cosine similarity math by hand.
- [ ] Ran `python3 modules/03-data-layer-engineering/src/pipeline.py` and verified `30 = 24 + 3 + 3`.
- [ ] Ran `python3 -m unittest discover -s modules/03-data-layer-engineering/tests -p "test_*.py" -v` (verifies idempotency and historical policy version retention).
- [ ] Scored at least 32/40 on the Module 03 assessment.
