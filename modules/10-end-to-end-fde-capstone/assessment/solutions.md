# Module 10 Assessment Solutions & Sample Scored Submission

## Formative Readiness Check Answers

1. `python3 shared/tools/run_demo.py` (paired with `python3 -m unittest discover -s . -p "test_*.py" -v` and `python3 shared/tools/validate_repo.py`).
2. **Technical Delivery (40):** integration 12, eval 10, reliability/rollback 8, approval/access 6, reproducibility 4. **Client Communication (30):** problem 8, trade-offs 6, demo 6, objections 5, decision request 5. **Economic Case (30):** assumptions 8, calculations 8, scenarios 6, capacity vs. cash 4, recommendation 4. Total = `100`.
3. `CASE-0042` proves grounded policy citation (`POL-DEMO v2 §4.2`), missing-evidence detection, and HITL idempotency; `CASE-0043` proves honest abstention (`insufficient_evidence`, `citations: []`) with zero fabricated rules.
4. (1) Local verification used synthetic data and Python stdlib; Docker, cloud Terraform apply, PySpark, and live LLM tuning remain untested locally. (2) Automated security tests verify engineering controls, not formal Legal/DPO compliance (`CTL-07` pending).
5. If Week 10 Gate 5 pilot telemetry falls below `4.0 net min saved/case`, `50%` adoption trajectory, or `90%` citation correctness (or triggers a SEV-1 incident), pause before committing Year-1 scaling OpEx.

---

## Sample Scored Reference Submission (`95 / 100` — PASS)

| Dimension | Score / Max | Rationale & Deductions Applied |
| :--- | :---: | :--- |
| **Technical Delivery** | **38 / 40** | `-1` pt in Evaluation Rigor (`EVAL-11` ambiguous query remains a rank-1 miss at `94.44%`); `-1` pt in Reliability (Docker image build and live cloud load-balancer drain remain untested locally). All other criteria full marks. |
| **Client Communication** | **29 / 30** | `-1` pt in Objection Handling (live viva delivery requires timed verbal rehearsal under 45 seconds per Q&A). Problem framing, ADR trade-offs, 4-beat demo, and Conditional-Go ask full marks. |
| **Economic Case** | **28 / 30** | `-2` pts in Assumptions/Sensitivity if candidate omits token-price shock test (`labs/independent-challenge.md`); `30/30` when full steady-state (`28.57%`), ramp-up (`21.43%`), Conservative (`-45.36%`), and Gate 5 stop-loss are presented. *(In `scorecard.csv` reference row, Economic Case = 30/30, Total = 97/100; above illustrates a 95/100 deduction example.)* |

## Common Deduction Traps

- **-10 pts:** Claiming `100%` cash realization on `400 hrs/mo` capacity released.
- **-8 pts:** Presenting only the happy path (`CASE-0042`) and omitting abstention (`CASE-0043`) or rollback proof.
- **-6 pts:** Reporting Docker, PySpark, or cloud Terraform `apply` as verified without running them.
- **-5 pts:** Claiming "full legal compliance" from passing unit tests alone.
