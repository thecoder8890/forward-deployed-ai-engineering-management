# Executive Investment Memo — Card-Dispute Support Assistant

- **To:** Chief Financial Officer & Head of Retail Operations, Meridian Retail Bank (Fictional Teaching Scenario)
- **From:** Forward Deployed Engineering Lead
- **Funding Request:** **INR 300,000** one-time Month-0 setup + **INR 30,000/month** recurring operating cap

## 1. Financial Summary (18-Month Horizon)

All figures below are deterministically verified by `deliverables/calculator.py` (`tests/test_calculator.py`).

| Scenario | Capacity Released / Mo | Realized Cash Benefit / Mo | Payback Month | 18-Mo Total Cost | 18-Mo Net Benefit | 18-Mo ROI |
| :--- | ---: | ---: | :---: | ---: | ---: | ---: |
| **Base (Steady-State)** | 400.0 hrs | INR 60,000 | **Month 10** | INR 840,000 | **INR 240,000** | **28.57%** |
| **Base (3-Month Ramp-Up)** | 400.0 hrs (M3+) | INR 60,000 (M3+) | **Month 12** | INR 840,000 | **INR 180,000** | **21.43%** |
| **Conservative Downside (Ramp-Up)** | 225.0 hrs (M3+) | INR 27,000 (M3+) | None (>18m) | INR 840,000 | -INR 381,000 | -45.36% |
| **Optimistic Upside (Ramp-Up)** | 625.0 hrs (M3+) | INR 112,500 (M3+) | **Month 5** | INR 840,000 | INR 1,095,000 | 130.36% |

## 2. Why This Business Case Is Conservative & Auditable

1. **Capacity vs. Cash Separation:** We do not claim 100% of the 400 freed analyst hours as cash. Only **50% (`INR 60,000/mo`)** is credited as realized cash (overtime reduction and deferred hiring).
2. **Conservative Time Savings:** We model **4.0 net minutes saved** per adopted case (vs. `18.42 min` M01 baseline) after deducting human-in-the-loop approval time and `CASE-0043` abstention fallbacks.
3. **Explicit Stop-Loss Gate:** Because the Conservative scenario (`45%` adoption, `3.0 min` saved, `40%` realization) is ROI-negative (`-45.36%`), funding is gated on Week 10 Pilot Gate 5 confirming ≥ 4.0 net minutes saved and ≥ 50% trajectory toward 60% adoption before committing to Year-1 run-rate scaling.

## 3. Decision Requested

Approve Phase 1 setup funding of **INR 300,000** under a Fixed-Fee Stage-Gate contract with Gate 5 stop-loss protection.
