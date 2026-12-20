# Module 10 Capstone Assessment & 100-Point Grading Rubric

Unlike Modules 01–09 (40 pts each), Module 10 uses the **100-point Capstone Rubric** (`40` Technical Delivery / `30` Client Communication / `30` Economic Case) plus 5 formative readiness checks.

---

## Formative Readiness Checks

1. Which single command verifies Modules 03, 04, 05, 06, 08, and 09 end-to-end offline?
2. What are the three exact capstone grading weights and their sub-criteria?
3. Why must `CASE-0042` and `CASE-0043` both appear in the executive live demo?
4. What two disclosures are mandatory when presenting this local repo to an enterprise client?
5. Under what condition does the Meridian investment case recommend pausing instead of scaling at Week 10?

---

## Official 100-Point Capstone Rubric (`deliverables/scorecard.csv`)

### 1. Technical Delivery (40 Points)
- **End-to-End Integration (12 pts):** `run_demo.py` cleanly chains M03 → M04 → M05 → M06 → M08 → M09 on `CASE-0042` and `CASE-0043`.
- **Evaluation Rigor (10 pts):** 24-case benchmark separates retrieval (`recall@3`) from answer quality (`citation_correctness`, `appropriate_abstention`, `0` forbidden violations).
- **Reliability & Rollback (8 pts):** Automated Release A → faulty Release B (`503`) → restored Release A (`200`) evidence generated and verified.
- **Approval & Access Controls (6 pts):** RBAC, Separation of Duties, tenant isolation, idempotent CRM write, and prompt-injection defense tested.
- **Reproducibility & Honesty (4 pts):** Offline Python stdlib execution; untested optional steps (Docker, PySpark, cloud IaC, live LLM) clearly marked.

### 2. Client Communication (30 Points)
- **Problem Framing (8 pts):** Anchored in M01 baseline (`18.42 min`, `33.33%` escalations) and clear non-goals (`CR-01` deferred).
- **Architecture Trade-Offs (6 pts):** Explains RAG vs. fine-tuning, advisory-only boundary, and trust zones clearly.
- **Live Demo Execution (6 pts):** Smooth 4-beat demo covering happy path, HITL/idempotency, abstention, and failure recovery.
- **Objection Handling (5 pts):** Concise, non-defensive viva answers grounded in evidence.
- **Decision Request (5 pts):** Unambiguous Conditional-Go ask with named owners and target dates.

### 3. Economic Case (30 Points)
- **Transparent Assumptions (8 pts):** Complete Month-0 setup and monthly recurring cost boundaries (`assumptions.csv`).
- **Calculation Accuracy (8 pts):** Verified Month-10 steady-state / Month-12 ramp-up payback and `28.57%` / `21.43%` 18-month ROI.
- **Scenario Sensitivity (6 pts):** Includes Ramp-Up, Conservative (`-45.36%`), and Optimistic (`130.36%`) cases.
- **Capacity vs. Cash Discipline (4 pts):** Explicitly distinguishes `400 hrs/mo` released from `INR 60,000/mo` realized cash (`50%`).
- **Go/No-Go Recommendation (4 pts):** Pairs funding request with a hard Week 10 Gate 5 stop-loss.

See [solutions.md](./solutions.md) for formative answers, a sample scored submission (`95/100`), and common deduction traps.
