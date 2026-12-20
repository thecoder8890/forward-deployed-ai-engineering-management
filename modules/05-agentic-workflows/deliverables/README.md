# Module 05 Deliverables Guide & Acceptance Checklist

## Required Reference Artifacts
1. [agent-state.md](./agent-state.md) — Ephemeral vs. durable state schema, isolation rules, and retention policy.
2. [tool-contracts.json](./tool-contracts.json) — Typed schemas, permissions, and retry bounds for all 4 tools.
3. [workflow-diagram.md](./workflow-diagram.md) — Explicit state-graph transitions including approve, reject, expire, revise, and abstain.
4. [approval-policy.md](./approval-policy.md) — Reviewer authorization, draft-version binding, and idempotency rules.
5. [sample-traces.jsonl](./sample-traces.jsonl) — Redacted action log across approved, rejected, expired, revised, and replayed runs.
6. [workflow-evaluation.csv](./workflow-evaluation.csv) — Controlled agent vs. non-agent linear baseline comparison.

## Acceptance Checklist
- [ ] `python3 -m unittest discover -s modules/05-agentic-workflows/tests -p "test_*.py" -v` passes all 5 tests.
- [ ] Approval permits exactly 1 simulated update; rejection/expiry/revision/unauthorized reviewer permits 0; replay permits 0 additional updates.
- [ ] Executable workflow feeds [Module 06](../../06-cloud-deployment-and-production/README.md).
