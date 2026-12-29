"""Mechanics tests for the breakout trend backtest.

Run with: python -m pytest tests/  (or plain python, see bottom)
These check the engine's behaviour, not profitability: a strategy that
only passes on one price series has proved nothing.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "strategies"))

from breakout_trend import backtest, demo_prices  # noqa: E402


def test_flat_prices_never_trade():
    result = backtest([100.0] * 400)
    assert result["trades"] == 0
    assert result["final_equity_multiple"] == 1.0
    assert result["max_drawdown"] == 0.0


def test_steady_uptrend_enters_and_holds():
    prices = [100.0 * (1.002**i) for i in range(500)]
    result = backtest(prices)
    assert result["trades"] >= 1
    assert result["final_equity_multiple"] > 1.0


def test_costs_reduce_equity():
    prices = demo_prices()
    free = backtest(prices, cost_per_trade=0.0)
    costly = backtest(prices, cost_per_trade=0.01)
    if free["trades"] > 0:
        assert costly["final_equity_multiple"] < free["final_equity_multiple"]


def test_metrics_are_well_formed():
    result = backtest(demo_prices())
    assert result["max_drawdown"] <= 0.0
    assert result["trades"] >= 0
    assert result["final_equity_multiple"] > 0.0


def test_short_series_returns_flat_result():
    # Fewer bars than the trend window: no signal can form, so the
    # engine must report flat zero-trade metrics, not crash.
    result = backtest([100.0] * 50)
    assert result["trades"] == 0
    assert result["final_equity_multiple"] == 1.0
    assert result["max_drawdown"] == 0.0


def test_higher_cost_never_helps():
    prices = demo_prices()
    equities = [
        backtest(prices, cost_per_trade=c)["final_equity_multiple"]
        for c in (0.0, 0.001, 0.005, 0.01)
    ]
    assert equities == sorted(equities, reverse=True)


if __name__ == "__main__":
    for name, fn in sorted(dict(globals()).items()):
        if name.startswith("test_"):
            fn()
            print(f"PASS {name}")
