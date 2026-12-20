# Executive Pitch Deck Outline (8 Slides, 12 Minutes)

1. **Slide 1 — Recommendation & Decision Ask:** Request Conditional Approval for 20-analyst advisory pilot (`INR 300,000` setup + `INR 30,000/mo` cap), gated on DPO sign-off and Week 10 stop-loss.
2. **Slide 2 — Baseline Pain Points (M01):** `18.42 min` mean active touch, `33.33%` escalations, `16.67%` unsupported recommendations; why policy lookup + evidence gaps dominate handling time.
3. **Slide 3 — Architecture & Why RAG + HITL (M02/M05):** Context diagram, trust boundaries, why RAG beats fine-tuning for quarterly policy updates, zero fund-movement guarantee (`CR-01` deferred).
4. **Slide 4 — Live Demo (`CASE-0042` & `CASE-0043`):** Run `shared/tools/run_demo.py` live—cited draft (`POL-DEMO v2 §4.2`), idempotent reviewer approval, and honest abstention.
5. **Slide 5 — Measured Accuracy & Operational Resilience (M03/M04/M06):** `94.44%` citation correctness, `100%` abstention, `30 = 24 + 3 + 3` data hygiene, and `PASSED` Release A/B/A rollback rehearsal.
6. **Slide 6 — Security & Governance Posture (M09):** PII redaction, indirect prompt-injection quarantine, RBAC/SoD, NIST AI RMF alignment, and honest disclosure of pending `CTL-07` DPO review.
7. **Slide 7 — Financial Case & Sensitivity (M08):** `400 hrs/mo` capacity vs. `INR 60,000/mo` realized cash (`50%` factor); Month-10/12 payback (`28.57%` / `21.43%` ROI); Conservative stop-loss (`-45.36%`).
8. **Slide 8 — 12-Week Execution Plan & Sign-Offs Needed (M07):** Gate 4–6 milestones, Week 11 reverse-shadowing drills, and named Sponsor/CFO/DPO actions for Monday.
