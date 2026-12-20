# Case Study — Meridian Retail Bank Executive Steering Committee Readout

> **Teaching Scenario Notice:** Meridian Retail Bank, committee feedback, and scores are synthetic self-study materials.

## Setting

In Week 12, the FDE Lead presented the completed Card-Dispute Support Assistant to Meridian's CFO, CRO, Head of Cards, and VP of Platform Engineering. Rather than delivering a slide-only vision pitch, the FDE ran `shared/tools/run_demo.py` live and walked through `CASE-0042`, `CASE-0043`, prompt-injection quarantine, automatic Release B rollback, and the Month-10/12 ROI model.

## Decisive Turning Points

1. **No Hidden Limitations:** Disclosing `EVAL-11` (`94.44%` vs `100%` citation correctness) and pending `CTL-07` DPO review upfront disarmed the CRO's skepticism and focused the meeting on concrete pilot guardrails.
2. **Capacity vs. Cash Rigor:** Separating `400 hrs/mo` capacity released from `INR 60,000/mo` realized cash (`50%` factor) and showing the `-45.36%` Conservative downside with a Gate 5 stop-loss earned immediate CFO credibility.
3. **Deterministic Proof:** Executing one offline command (`run_demo.py`) proved that M03, M04, M05, M06, M08, and M09 work together without brittle mocks or network flakiness.

## Decision Outcome

The Steering Committee approved **Conditional Go** for the 20-analyst pilot (`INR 300,000` Fixed-Fee Stage-Gate setup + `INR 30,000/mo` OpEx cap), with `CR-01` deferred to Phase 2 and Week 11 reverse-shadowing drills locked as the FDE exit criterion.
