# ADR-001: Hybrid Deterministic + VPC-Hosted RAG Architecture (Completed Example)

- **Status:** Accepted
- **Date:** 2026-03-15
- **Deciders:** FDE Lead, CRM Platform Lead, Head of Retail Compliance, VP Card Operations

## Context & Constraints
Meridian Retail Bank requires a card-dispute assistant for 10,000 monthly disputes. Policies (`POL-DEMO`) change frequently; raw PII cannot leave the bank VPC; CRM writes require human approval; CRM returns 503 during nightly batch windows.

## Decision
Adopt **Option 3 (Adapt Open Stack in VPC)**: combine deterministic Python logic (transaction state comparison, minor-unit math, effective-date filtering, approval state machine) with VPC-hosted RAG retrieval and schema-validated drafting.

## Alternatives Rejected
1. **Option 1 — Turnkey SaaS (Weighted 2.95/5):** Fails VPC data residency and limits custom HITL audit controls.
2. **Option 2 — Full Custom + Fine-Tuned Model (Weighted 3.65/5):** Misses 12-week pilot timeline and requires retraining on every policy revision.

## Consequences & Trade-Offs
- **Positive:** Instant policy version updates via re-indexing; zero PII egress; auditable citations and abstention.
- **Negative:** Bank engineering owns container/VPC operations and index freshness monitoring.

## Conditions That Would Reverse This Decision
- Revisit fine-tuning only if dispute volume exceeds 250,000 cases/month or strict sub-500ms air-gapped latency requires a compact domain model.
- Revisit turnkey SaaS only if Compliance approves vendor-hosted processing with contractual zero-retention and bank-owned audit logs.
