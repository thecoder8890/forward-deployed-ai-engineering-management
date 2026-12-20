#!/usr/bin/env python3
"""Unit tests for Module 08 deterministic ROI & cash-flow calculator."""

from __future__ import annotations

import pathlib
import sys
import unittest

M08_DELIV = pathlib.Path(__file__).resolve().parents[1] / "deliverables"
if str(M08_DELIV) not in sys.path:
    sys.path.insert(0, str(M08_DELIV))

from calculator import EconomicsConfig, evaluate_economics  # noqa: E402


class TestEconomicsCalculator(unittest.TestCase):
    def test_canonical_steady_state_base_case(self) -> None:
        res = evaluate_economics(EconomicsConfig(name="base_steady_state"))
        self.assertEqual(res["steady_state_minutes_released_per_month"], 24_000.0)
        self.assertEqual(res["steady_state_hours_released_per_month"], 400.0)
        self.assertEqual(res["steady_state_realized_benefit_per_month_inr"], 60_000.0)
        self.assertEqual(res["steady_state_net_operating_benefit_per_month_inr"], 30_000.0)
        self.assertEqual(res["payback_month"], 10)
        self.assertEqual(res["total_realized_benefit_inr"], 1_080_000.0)
        self.assertEqual(res["total_cost_inr"], 840_000.0)
        self.assertEqual(res["net_benefit_inr"], 240_000.0)
        self.assertEqual(res["roi_pct"], 28.57)

    def test_realistic_adoption_ramp_up(self) -> None:
        res = evaluate_economics(
            EconomicsConfig(name="base_ramp", adoption_ramp=(0.20, 0.40, 0.60))
        )
        # Months 1-2 lose INR 60,000 relative to steady state -> payback shifts to Month 12
        self.assertEqual(res["payback_month"], 12)
        self.assertEqual(res["total_realized_benefit_inr"], 1_020_000.0)
        self.assertEqual(res["net_benefit_inr"], 180_000.0)
        self.assertEqual(res["roi_pct"], 21.43)

    def test_conservative_vs_optimistic_ordering(self) -> None:
        cons = evaluate_economics(
            EconomicsConfig(
                name="conservative",
                adoption_rate=0.45,
                net_minutes_saved_per_case=3.0,
                cash_realization_rate=0.40,
            )
        )
        opt = evaluate_economics(
            EconomicsConfig(
                name="optimistic",
                adoption_rate=0.75,
                net_minutes_saved_per_case=5.0,
                cash_realization_rate=0.60,
            )
        )
        self.assertLess(cons["net_benefit_inr"], 0.0)
        self.assertIsNone(cons["payback_month"])
        self.assertGreater(opt["roi_pct"], 100.0)
        self.assertLessEqual(opt["payback_month"], 4)

    def test_zero_adoption_and_zero_cost_edge_cases(self) -> None:
        zero_adopt = evaluate_economics(EconomicsConfig(name="zero_adoption", adoption_rate=0.0))
        self.assertEqual(zero_adopt["total_realized_benefit_inr"], 0.0)
        self.assertEqual(zero_adopt["net_benefit_inr"], -840_000.0)
        self.assertEqual(zero_adopt["roi_pct"], -100.0)
        self.assertIsNone(zero_adopt["payback_month"])

        zero_cost = evaluate_economics(
            EconomicsConfig(
                name="zero_cost",
                setup_cost_month0_inr=0.0,
                monthly_recurring_cost_inr=0.0,
            )
        )
        self.assertEqual(zero_cost["total_cost_inr"], 0.0)
        self.assertIsNone(zero_cost["roi_pct"])
        self.assertEqual(zero_cost["payback_month"], 0)


if __name__ == "__main__":
    unittest.main()
