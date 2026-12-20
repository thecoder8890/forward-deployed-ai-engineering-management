# Module 10 One-Page Revision

## Key Decisions

- **Anchor on One End-to-End Thread:** Trace `CASE-0042` and `CASE-0043` across M01–M09 via `shared/tools/run_demo.py`.
- **Balance All Three Rubric Pillars:** `40` Technical + `30` Communication + `30` Economics = `100` pts (never over-index on code while neglecting CFO economics or CRO risk).
- **Lead with the Decision Ask:** Open the executive readout with **Conditional Go** (`INR 300,000` setup + `INR 30,000/mo` cap), pending `CTL-07` DPO sign-off and Week 10 Gate 5 stop-loss.
- **Disclose Scope Boundaries Proactively:** Clearly distinguish verified local Python tests from untested Docker/cloud/PySpark/live-LLM steps.

## Common Mistakes

1. Running a live executive demo dependent on flaky Wi-Fi or unverified external APIs.
2. Presenting conflicting numbers between `calculator.py`, `scenarios.csv`, and `executive-summary.md`.
3. Hiding `EVAL-11` (`94.44%` citation correctness) instead of explaining how HITL `SoD` mitigates it.
4. Ending an executive presentation without naming who signs what by when.

## Five Interview Questions & Concise Answers

1. **What separates a Forward Deployed Engineer from a traditional backend engineer in an executive readout?**
   An FDE connects technical proof (evals, rollback, security controls) directly to operational workflow change, commercial pricing, and auditable ROI so executives can make a Go/No-Go decision.
2. **Why do you show `CASE-0043` (abstention) and faulty Release B (`503`) in a client demo?**
   Executives in regulated industries trust systems whose failure modes are predictable, fail-closed, and rehearsed—not black boxes that only look good on happy-path prompts.
3. **How do you handle a tough question whose answer is "we haven't tested that yet"?**
   State directly what *is* verified, what remains untested (e.g., Docker CI build, DPO DPA review), and the exact milestone and owner scheduled to close it before live traffic.
4. **Why is Conditional Approval stronger than asking for Unconditional Go-Live in Week 12?**
   It respects Legal/DPO authority (`CTL-07`) and caps blast radius to 20 trained analysts while keeping momentum moving on Phase 1 setup.
5. **What single artifact ties the entire 10-module curriculum together?**
   `shared/tools/run_demo.py` paired with `deliverables/evidence-index.md`—proving data hygiene, grounded RAG, HITL workflow, rollback, ROI, and security controls agree on the same canonical cases.
