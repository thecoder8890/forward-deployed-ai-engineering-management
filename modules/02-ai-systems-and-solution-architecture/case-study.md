# Case Study: Architecting a Regulated Card-Dispute Assistant *(Fictional)*

> **Provenance Notice:** AWS Well-Architected and REST idempotency patterns reflect official engineering documentation. All Meridian Bank traffic figures, CRM latency constraints, and vendor option scores are **fictional teaching scenarios**.

## Client Context & Baseline
- **Client:** Meridian Retail Bank (10,000 card disputes/month; Spring Boot CRM + Kafka + PostgreSQL).
- **Constraints:** Zero PAN/email egress outside VPC; mandatory human approval before CRM case-note writes; weekly policy updates; nightly CRM maintenance returning HTTP 503.

## Architectural Decision & Trade-Offs
- **Chosen:** Hybrid deterministic pre-checks + VPC-hosted RAG + explicit approval gateway (`ADR-001`, weighted score `4.30/5.00`).
- **Rejected:** Turnkey SaaS (`2.95/5.00`, residency/audit gap) and Fine-Tuning Only (`3.65/5.00`, weekly retrain overhead).
- **Degradation Behavior:** When generation fails, deterministic policy retrieval still surfaces active `POL-DEMO` v2 sections; when CRM returns `503`, the UI switches to policy-only search mode with a visible degraded banner.
