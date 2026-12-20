# Module 08 One-Page Revision

## Key Decisions

- **Full Cost Boundary:** Total Cost = Month-0 Setup (`INR 300,000`) + Horizon × Monthly OpEx (`18 × INR 30,000 = INR 540,000`) = `INR 840,000`.
- **Capacity ≠ Cash:** `400 hrs/mo` released (`INR 120,000` gross) × `50%` realization = `INR 60,000/mo` realized cash.
- **Canonical Base Metrics:** Net op benefit `INR 30,000/mo`, payback **Month 10** (Month 12 with 3-month ramp-up), 18-month net benefit `INR 240,000` (`28.57%` ROI; `21.43%` with ramp-up).
- **Stop-Loss Protection:** Pair every investment memo with a Conservative scenario and a pilot kill/pause gate.

## Common Mistakes

1. Claiming 100% cash realization on fractional minutes saved.
2. Omitting SME evaluation maintenance and hosting from monthly OpEx.
3. Ignoring Months 1–3 adoption ramp-up when promising a payback date.
4. Allowing division-by-zero crashes in zero-cost edge cases.

## Five Interview Questions & Concise Answers

1. **Why do CFOs reject AI ROI decks that multiply minutes saved by hourly wage?**
   Because saving 4 minutes per case across a team releases capacity, not immediate payroll cash, unless tied to avoided overtime, deferred hiring, or reallocated spend (captured via a realization factor).
2. **What is the difference between steady-state payback and ramp-up payback?**
   Steady-state assumes full adoption on Day 1 (Month 10 here); ramp-up models gradual onboarding (20% → 40% → 60%), which creates an early deficit and shifts payback to Month 12.
3. **How do you prevent LLM token bills from blowing up monthly OpEx?**
   Enforce top-$k$ chunk budgets, deterministic pre-filters, tiered model routing, and per-case cost alerts.
4. **When is Fixed-Fee Stage-Gate better than Gainshare?**
   During a first-time 12-week pilot where audited baseline attribution does not yet exist; Fixed-Fee caps client Month-0 exposure while gates protect quality.
5. **What single metric tells you whether to scale or pause after Week 10?**
   Whether observed net minutes saved (≥ 4.0 min) and adoption trajectory (≥ 50% heading to 60%) clear the break-even threshold (`46.67%` adoption at 4.0 min).
