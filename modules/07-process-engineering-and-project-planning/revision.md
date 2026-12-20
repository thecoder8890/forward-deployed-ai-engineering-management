# Module 07 One-Page Revision

## Key Decisions

- **Map waste before coding:** Measure as-is active touch time (`18.42 min` in M01) and budget conservative net savings (`4.0 min`) after reviewer overhead.
- **Slice vertically:** Ship `CASE-0042` + `CASE-0043` end-to-end by Week 4; never defer integration to Week 10.
- **Model SME bottlenecks explicitly:** Net capacity = $\text{Headcount} \times \text{Days} \times \text{Hrs/Day} \times \text{Focus Factor} \times \text{Allocation}$.
- **Control scope via CRs:** Price every mid-pilot addition in weeks, risk tier, and eval effort (`CR-01`).
- **Prove handoff via reverse-shadowing:** Client staff must execute policy refresh, rollback, and access revocation before FDE roll-off.

## Common Mistakes

1. Confusing the simulated 12-week client delivery plan with the learner's 6-month self-study schedule (`STUDY-PLAN.md`).
2. Planning at 100% focus factor (zero buffer for meetings, incidents, or CAB delays).
3. Accepting verbal scope additions without re-baselining schedule and Compliance review.
4. Treating a static wiki handover as operational readiness.

## Five Interview Questions & Concise Answers

1. **Why do enterprise AI pilots often stall at Week 8 even when engineering is on track?**
   Because part-time Compliance, Legal, and Ops SME review bandwidth and CAB lead times were not modeled in the sprint capacity plan.
2. **How do you handle a VP asking for an extra feature halfway through a 12-week pilot?**
   Write a 1-page Change Request showing schedule, risk, and eval impact, and ask the Sponsor to choose between deferring to Phase 2 or formally moving Go-Live.
3. **What is the difference between theoretical time saved and net time saved?**
   Theoretical time saved ignores reviewer verification, exception handling (`insufficient_evidence`), and UI switching; net time saved deducts those overheads so ROI stays credible.
4. **What belongs in a Week 11 reverse-shadowing drill?**
   The client team leads a policy index refresh, a faulty-release rollback rehearsal, and a reviewer access revocation while FDEs observe.
5. **When should a weekly executive status move from GREEN to AMBER?**
   Whenever an unresolved decision, SME bottleneck, or dependency threatens an upcoming stage gate within 2 sprints, even if current engineering tasks are complete.
