#!/usr/bin/env python3
"""Module 08 Deterministic ROI, Payback & Cash-Flow Calculator (Python stdlib only).

Canonical steady-state verification check:
- 10,000 monthly cases, 60% adoption, 4 net min saved/case, INR 5/min, 50% cash realization
- INR 30,000/mo recurring cost, INR 300,000 Month-0 setup, 18-month horizon
-> 24,000 min (400 hrs) released/mo, INR 60,000 realized benefit/mo, INR 30,000 net operating benefit/mo
-> Payback at end of Month 10
-> 18-month totals: INR 1,080,000 benefit, INR 840,000 cost, INR 240,000 net benefit, 28.57% ROI
"""

from __future__ import annotations

import csv
import json
import pathlib
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class EconomicsConfig:
    name: str
    monthly_cases: int = 10_000
    adoption_rate: float = 0.60
    net_minutes_saved_per_case: float = 4.0
    cost_per_minute_inr: float = 5.0
    cash_realization_rate: float = 0.50
    monthly_recurring_cost_inr: float = 30_000.0
    setup_cost_month0_inr: float = 300_000.0
    horizon_months: int = 18
    adoption_ramp: tuple[float, ...] = ()  # Optional per-month adoption overrides for Months 1..k


def evaluate_economics(cfg: EconomicsConfig) -> dict[str, Any]:
    """Compute monthly cash flows, payback month, and horizon totals."""
    if cfg.horizon_months < 1:
        raise ValueError("horizon_months must be >= 1")
    if not (0.0 <= cfg.adoption_rate <= 1.0) or not (0.0 <= cfg.cash_realization_rate <= 1.0):
        raise ValueError("adoption_rate and cash_realization_rate must be in [0.0, 1.0]")

    rows: list[dict[str, Any]] = []
    cum_cost = float(cfg.setup_cost_month0_inr)
    cum_benefit = 0.0
    cum_net = -cum_cost
    payback_month: int | None = 0 if cum_cost == 0.0 else None

    rows.append(
        {
            "month": 0,
            "adoption_rate": 0.0,
            "minutes_released": 0.0,
            "hours_released": 0.0,
            "gross_capacity_value_inr": 0.0,
            "realized_benefit_inr": 0.0,
            "cost_inr": round(cum_cost, 2),
            "net_cash_flow_inr": round(-cum_cost, 2),
            "cumulative_benefit_inr": 0.0,
            "cumulative_cost_inr": round(cum_cost, 2),
            "cumulative_net_inr": round(cum_net, 2),
        }
    )

    for m in range(1, cfg.horizon_months + 1):
        eff_adoption = cfg.adoption_ramp[m - 1] if (m - 1) < len(cfg.adoption_ramp) else cfg.adoption_rate
        mins_released = cfg.monthly_cases * eff_adoption * cfg.net_minutes_saved_per_case
        hrs_released = mins_released / 60.0
        gross_value = mins_released * cfg.cost_per_minute_inr
        realized_benefit = gross_value * cfg.cash_realization_rate
        cost = float(cfg.monthly_recurring_cost_inr)
        net_flow = realized_benefit - cost

        cum_benefit += realized_benefit
        cum_cost += cost
        cum_net = cum_benefit - cum_cost
        if payback_month is None and cum_net >= 0.0:
            payback_month = m

        rows.append(
            {
                "month": m,
                "adoption_rate": round(eff_adoption, 4),
                "minutes_released": round(mins_released, 2),
                "hours_released": round(hrs_released, 2),
                "gross_capacity_value_inr": round(gross_value, 2),
                "realized_benefit_inr": round(realized_benefit, 2),
                "cost_inr": round(cost, 2),
                "net_cash_flow_inr": round(net_flow, 2),
                "cumulative_benefit_inr": round(cum_benefit, 2),
                "cumulative_cost_inr": round(cum_cost, 2),
                "cumulative_net_inr": round(cum_net, 2),
            }
        )

    roi_pct: float | None = round((cum_net / cum_cost) * 100.0, 2) if cum_cost > 0 else None

    steady_mins = cfg.monthly_cases * cfg.adoption_rate * cfg.net_minutes_saved_per_case
    steady_benefit = steady_mins * cfg.cost_per_minute_inr * cfg.cash_realization_rate
    steady_net_op = steady_benefit - cfg.monthly_recurring_cost_inr

    return {
        "scenario": cfg.name,
        "steady_state_minutes_released_per_month": round(steady_mins, 2),
        "steady_state_hours_released_per_month": round(steady_mins / 60.0, 2),
        "steady_state_realized_benefit_per_month_inr": round(steady_benefit, 2),
        "steady_state_net_operating_benefit_per_month_inr": round(steady_net_op, 2),
        "payback_month": payback_month,
        "horizon_months": cfg.horizon_months,
        "total_realized_benefit_inr": round(cum_benefit, 2),
        "total_cost_inr": round(cum_cost, 2),
        "net_benefit_inr": round(cum_net, 2),
        "roi_pct": roi_pct,
        "cash_flows": rows,
    }


def write_deliverable_csvs(deliverables_dir: pathlib.Path) -> dict[str, Any]:
    deliverables_dir.mkdir(parents=True, exist_ok=True)

    base_steady = EconomicsConfig(name="base_steady_state")
    base_ramp = EconomicsConfig(name="base_with_ramp_up", adoption_ramp=(0.20, 0.40, 0.60))
    conservative = EconomicsConfig(
        name="conservative",
        adoption_rate=0.45,
        net_minutes_saved_per_case=3.0,
        cash_realization_rate=0.40,
        adoption_ramp=(0.15, 0.30, 0.45),
    )
    optimistic = EconomicsConfig(
        name="optimistic",
        adoption_rate=0.75,
        net_minutes_saved_per_case=5.0,
        cash_realization_rate=0.60,
        adoption_ramp=(0.35, 0.55, 0.75),
    )

    results = [evaluate_economics(c) for c in (base_steady, base_ramp, conservative, optimistic)]

    # Write steady-state base cash-flow.csv
    cf_path = deliverables_dir / "cash-flow.csv"
    cf_fields = list(results[0]["cash_flows"][0].keys())
    with cf_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=cf_fields)
        writer.writeheader()
        writer.writerows(results[0]["cash_flows"])

    # Write scenarios.csv
    sc_path = deliverables_dir / "scenarios.csv"
    sc_fields = [
        "scenario",
        "steady_state_hours_released_per_month",
        "steady_state_realized_benefit_per_month_inr",
        "steady_state_net_operating_benefit_per_month_inr",
        "payback_month",
        "total_realized_benefit_inr",
        "total_cost_inr",
        "net_benefit_inr",
        "roi_pct",
    ]
    with sc_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=sc_fields)
        writer.writeheader()
        for r in results:
            writer.writerow({k: r[k] for k in sc_fields})

    return {r["scenario"]: {k: r[k] for k in sc_fields} for r in results}


if __name__ == "__main__":
    out_dir = pathlib.Path(__file__).resolve().parent
    summary = write_deliverable_csvs(out_dir)
    print(json.dumps(summary, indent=2))
