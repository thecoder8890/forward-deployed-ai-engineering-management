# Module 07 Assessment (40 Points)

- **Passing Threshold:** 32 / 40 (80%)
- **Breakdown:** 8 MCQs (8 pts) + 3 Scenario Questions (12 pts) + 1 Practical Task (20 pts)

---

## Part A — Multiple Choice (1 point each, 8 points total)

1. **Why do FDEs prefer vertical slicing over horizontal layer-by-layer delivery?**
   - A. Vertical slicing surfaces data, policy-grounding, and integration risks in the first 2–4 weeks rather than Week 10.
   - B. Horizontal slicing is forbidden in Python projects.
   - C. Vertical slicing eliminates the need for evaluation sets.
   - D. Horizontal slicing requires fewer engineers.

2. **A 3-person team works a 10-day sprint (8 hrs/day) at 0.75 focus factor and 100% allocation. What is their net sprint capacity?**
   - A. 240 hours
   - B. 180 hours
   - C. 120 hours
   - D. 60 hours

3. **In an enterprise banking AI pilot, which resource is most frequently the hidden schedule bottleneck?**
   - A. Python execution speed
   - B. Git branch creation
   - C. Part-time Compliance, Legal, and Operations SME review bandwidth
   - D. JSON serialization libraries

4. **How should an FDE respond when a senior stakeholder requests a major new feature mid-pilot (e.g., automated provisional credit)?**
   - A. Add it quietly over the weekend to impress the stakeholder.
   - B. Refuse immediately without explanation.
   - C. Issue a formal Change Request quantifying schedule, risk, and scope options (e.g., defer to Phase 2 vs. re-baseline Go-Live) for Sponsor decision.
   - D. Drop the evaluation suite to make room for the new feature.

5. **Why is the 12-week client delivery plan in Module 07 kept separate from `STUDY-PLAN.md`?**
   - A. Because 12 weeks equals 125 hours.
   - B. Because `STUDY-PLAN.md` is the learner's 6-month self-study schedule, whereas Module 07 models a simulated client project timeline.
   - C. Because Module 07 has no reading hours.
   - D. They are identical and can be merged.

6. **What makes an operational handoff genuinely complete at Week 12?**
   - A. Emailing a 50-page PDF runbook on the final afternoon.
   - B. Having the client's engineers independently execute reverse-shadowing drills (policy refresh, rollback, access revocation) while FDEs observe.
   - C. Keeping FDE root credentials active indefinitely.
   - D. Turning off monitoring alerts so the client is not paged.

7. **Why do we budget 4.0 net minutes saved per adopted case instead of the 11.4-minute theoretical maximum?**
   - A. Because the Python script takes 7.4 minutes to run.
   - B. Because real-world workflows incur reviewer verification time, abstention fallback (`CASE-0043`), and tool context-switching overhead.
   - C. Because analysts work only 4 minutes per hour.
   - D. Because `m01_tickets.csv` had a mean of 4.0 minutes.

8. **Which condition should block Gate 2 (Data & RAG Core) from advancing to the Assisted Pilot?**
   - A. Citation correctness is 94.44% and abstention is 100%.
   - B. Appropriate abstention drops to 40% (the model hallucinates policies on missing-policy cases).
   - C. Zero PII leaks were detected.
   - D. The rollback rehearsal passed.

---

## Part B — Scenario Questions (4 points each, 12 points total)

9. **Capacity Crunch:** Sprint 3 requires 18 hours of Compliance SME review, but the SME is allocated at 20% (12 net hours/sprint). Propose two concrete ways to resolve the 6-hour deficit without skipping evaluation review.
10. **Executive RAG Status:** Your engineering deliverables are on schedule, but the Executive Sponsor has not yet signed `CR-01` and CAB review is not yet booked. Should your Week 6 status be GREEN, AMBER, or RED? Justify your choice.
11. **Adoption Failure Mode:** Three weeks into the pilot, technical accuracy is 95%, yet analyst adoption is only 15%. List three root causes to investigate and one concrete fix for each.

---

## Part C — Practical Task (20 points)

Using `labs/template-plan.md`, produce a complete 12-week plan and capacity check for a second bank workflow (e.g., merchant chargeback document verification) including: (a) as-is vs. to-be time table, (b) 6-sprint stage gates, (c) explicit SME capacity calculation, and (d) a 3-drill reverse-shadowing handoff checklist. See [solutions.md](./solutions.md) for the scoring rubric.
