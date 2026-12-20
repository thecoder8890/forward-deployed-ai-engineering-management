# Module 10 Deliverables — End-to-End FDE Capstone Pack

## Submission Guide

1. **[client-brief.md](./client-brief.md)** — Steering Committee brief and scope constraints for Meridian Retail Bank.
2. **[demo-script.md](./demo-script.md)** — 4-beat live demo script (`CASE-0042` cited draft + HITL + idempotency, `CASE-0043` abstention, M09 security, M06 rollback).
3. **[evidence-index.md](./evidence-index.md)** — Complete traceability map from every executive claim back to M01–M09 scripts, CSVs, and tests.
4. **[executive-summary.md](./executive-summary.md)** — 1-page C-suite brief synthesizing technical, risk, and financial findings.
5. **[pitch-outline.md](./pitch-outline.md)** — 8-slide Pyramid Principle presentation structure.
6. **[viva.md](./viva.md)** — 15 executive and technical defense Q&As.
7. **[scorecard.csv](./scorecard.csv)** — Official 100-point rubric (`40` Technical / `30` Communication / `30` Economics).
8. **[final-recommendation.md](./final-recommendation.md)** — Formal Conditional-Go decision request with stop-loss and pending external sign-offs.

## Acceptance Checklist

- [ ] `python3 shared/tools/run_demo.py` passes all 6 integrated stages offline.
- [ ] `scorecard.csv` weights sum to exactly `100` (`40 + 30 + 30`).
- [ ] Every metric in `executive-summary.md` matches verified outputs in M01–M09.
- [ ] Untested optional integrations (PySpark runtime, Docker build, cloud Terraform apply, live LLM, brochure PDF) are explicitly disclosed.
