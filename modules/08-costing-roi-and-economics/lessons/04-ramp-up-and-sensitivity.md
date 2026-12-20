# L04 — Adoption Ramp-Up, Scenario Sensitivity & Stop-Loss Gates

## Client Decision

Meridian's COO pushes back: *"Analysts will not hit 60% adoption on Day 1. What happens to payback if adoption ramps 20% → 40% → 60% over Months 1–3, or if adoption stalls at 45% with only 3 minutes saved?"*

## Terminology & First Principles

- **Adoption Ramp-Up:** Real enterprise rollouts start with a pilot cohort (`20%` in Month 1), expand to half the floor (`40%` in Month 2), and hit steady state (`60%`) in Month 3. Early months often run at an **operating deficit**, pushing payback later.
- **Three-Scenario Sensitivity Analysis:** Never hand a CFO a single point forecast. Show **Conservative**, **Base (Steady-State & Ramp-Up)**, and **Optimistic** cases side-by-side (`deliverables/scenarios.csv`).
- **Stop-Loss Gate:** Tie negative downside scenarios to a concrete operational pause trigger (Week 10 Gate 5) so the bank limits maximum capital at risk.

### Scenario Decision & Stop-Loss Routing

```mermaid
flowchart TD
    S["Run 4 Scenarios in calculator.py<br/>(18-Month Horizon, Total Cost = INR 840k)"]
    S --> OPT["Optimistic (75% adopt, 5m, 60% real)<br/>Payback: M5 | Net: +INR 1,095k | ROI: +130.36%"]
    S --> BASE["Base Steady / Ramp (60% adopt, 4m, 50% real)<br/>Payback: M10 / M12 | Net: +INR 240k / +180k<br/>ROI: +28.57% / +21.43% (CLEARS HURDLES)"]
    S --> CONS["Conservative (45% adopt, 3m, 40% real)<br/>Payback: None | Net: -INR 381k | ROI: -45.36%"]
    CONS --> STOP["Trigger Week 10 Gate 5 Stop-Loss:<br/>Pause Year-1 Scaling if <4.0m Saved or <50% Adoption"]
```

## Worked Example — Verified Ramp-Up Delta (`20% → 40% → 60%`)

- **Month 1 (`20%` adoption):** Realized benefit = `INR 20,000` vs. OpEx `INR 30,000` → Net flow **`-INR 10,000`** (`INR 40,000` below steady state).
- **Month 2 (`40%` adoption):** Realized benefit = `INR 40,000` vs. OpEx `INR 30,000` → Net flow **`+INR 10,000`** (`INR 20,000` below steady state).
- **Month 3+ (`60%` adoption):** Steady `+INR 30,000/mo`.
- **Total Ramp-Up Impact:** `INR 60,000` less cumulative benefit → payback moves from **Month 10 → Month 12** (still clears the 12-month hurdle!) and 18-month ROI adjusts from `28.57%` → **`21.43%`** (`180,000 / 840,000`).

## Where It Fails & Anti-Patterns

1. **Hiding Negative Downside Scenarios:** Presenting only Base and Optimistic makes Finance distrust the entire deck.
2. **Forgetting Break-Even Sensitivity:** At 4.0 min saved and 50% realization, minimum steady-state adoption to break even in 18 months is **`46.67%`**—knowing that exact number tells Ops where the red line sits.

## Hands-On Exercise

Inspect [`../deliverables/scenarios.csv`](../deliverables/scenarios.csv) and run `python3 -m unittest discover -s modules/08-costing-roi-and-economics/tests -p "test_*.py" -v`.
