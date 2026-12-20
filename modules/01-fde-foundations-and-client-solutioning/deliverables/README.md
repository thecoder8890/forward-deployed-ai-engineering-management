# Module 01 Deliverables Guide & Acceptance Checklist

## Required Reference Artifacts
1. [problem-statement.md](./problem-statement.md) — Signed one-page engagement charter with scope exclusions and stop criteria.
2. [stakeholder-map.csv](./stakeholder-map.csv) — Influence/interest classification and RACI decision rights.
3. [metric-dictionary.csv](./metric-dictionary.csv) — Auditable formulas, denominators, baselines, and owners (`MET-01`..`MET-04`).
4. [discovery-decisions.md](./discovery-decisions.md) — Key discovery findings, rejected alternatives, and incident ownership boundaries.

## Acceptance Checklist
- [ ] A second team can recompute every metric in `metric-dictionary.csv` from `shared/data/m01_tickets.csv`.
- [ ] Missing timestamp (`TKT-005`) and interrupted work (`TKT-004`) are explicitly handled.
- [ ] Pilot approvers (VP Operations + Compliance Lead veto) are unambiguously named.
- [ ] Refund approval and unapproved CRM writes are explicitly excluded.

## Downstream Consumers
- Metric IDs and scope exclusions feed [Module 02: AI System Engineering & Solution Architecture](../../02-ai-systems-and-solution-architecture/README.md) and [Module 08: Costing, ROI & Economic Accountability](../../08-costing-roi-and-economics/README.md).
