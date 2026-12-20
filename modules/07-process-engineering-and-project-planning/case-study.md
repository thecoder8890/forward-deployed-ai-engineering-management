# Case Study — Rescuing a Stalled 12-Week Bank Pilot

> **Teaching Scenario Notice:** Meridian Retail Bank, timeline figures, and stakeholder quotes are synthetic teaching materials.

## Baseline Problem

In an earlier attempted AI pilot (prior vendor), Meridian's team spent 8 weeks building a horizontal vector database and generic prompt wrapper before showing anything to Dispute Operations. When analysts finally saw it in Week 9, it lacked policy version filtering, triggered a Compliance freeze, and missed the 12-week window.

## FDE Intervention & Trade-Offs

The Forward Deployed Engineering pod reset the engagement around three rules:
1. **Vertical Slice by Week 4:** Deliver `CASE-0042` end-to-end with `POL-DEMO v2 §4.2` citations and `CASE-0043` abstention before expanding scope.
2. **Explicit SME Capacity Modeling:** Treat Compliance SME hours (12–15 hrs/sprint) as a first-class constraint in `capacity.csv`.
3. **Formal Change Control (`CR-01`):** When the Head of Cards requested automated provisional credit in Week 6, the FDE issued `CR-01` showing the +5-week impact and won Sponsor approval to defer it to Phase 2.

## Measurable Impact (Simulated Pilot Target)

By locking scope and gating Week 9 launch on automated evaluation (`94.44%` citation correctness) and rollback evidence, the pilot stays on track for Week 9 assisted launch with a conservative `4.0 net min/case` target (vs. `18.42 min` M01 baseline).
