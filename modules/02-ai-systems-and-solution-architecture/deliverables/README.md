# Module 02 Deliverables Guide & Acceptance Checklist

## Required Reference Artifacts
1. [system-context.md](./system-context.md) — System context diagram, trust boundaries, and data ownership.
2. [component-design.md](./component-design.md) — Dual-path RAG and CRM integration component architecture.
3. [request-sequences.md](./request-sequences.md) — End-to-end sequence traces for happy path (`CASE-0042`), missing policy (`CASE-0043`), and CRM `503` outage.
4. [integration-contract.json](./integration-contract.json) — Machine-readable CRM read/write contract with correlation IDs, idempotency, and minor-unit rules.
5. [option-matrix.csv](./option-matrix.csv) — Weighted build/buy/adapt comparison and sensitivity test.
6. [adr-001.md](./adr-001.md) — Signed Architecture Decision Record.

## Acceptance Checklist
- [ ] `python3 -m unittest discover -s modules/02-ai-systems-and-solution-architecture/tests -p "test_*.py" -v` passes.
- [ ] All three paths (success, missing policy, CRM outage) are traced from input to user-visible response.
- [ ] Stable document IDs (`POL-DEMO`, version, section) are handed to [Module 03](../../03-data-layer-engineering/README.md) and approval boundary to [Module 05](../../05-agentic-workflows/README.md).
