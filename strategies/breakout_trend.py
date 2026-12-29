"""Donchian-style breakout trend follower with cost-aware metrics.

Rules (daily bars):
  - Enter long when close breaks above the prior `entry_lookback`-day high
    AND close is above the `trend_window`-day moving average.
  - Exit when close breaks below the prior `exit_lookback`-day low.
  - Every position change pays `cost_per_trade` (fraction of equity).

The demo runs on synthetic data so the mechanics are visible with no
market-data dependency. Replace `demo_prices()` with real OHLCV closes
to test on actual markets. Research only — not financial advice.
"""

from __future__ import annotations

import math
import random
import statistics


def demo_prices(n: int = 1500, seed: int = 42) -> list[float]:
    """Synthetic price series with trending and choppy regimes."""
    rng = random.Random(seed)
    price, series = 100.0, []
    for i in range(n):
        drift = 0.0012 if (i // 250) % 2 == 0 else -0.0004
        price *= math.exp(drift + rng.gauss(0, 0.015))
        series.append(price)
    return series


def backtest(
    closes: list[float],
    entry_lookback: int = 30,
    exit_lookback: int = 10,
    trend_window: int = 200,
    cost_per_trade: float = 0.001,
) -> dict:
    equity, curve, position, trades = 1.0, [], 0, 0
    start = max(entry_lookback, exit_lookback, trend_window)
    if len(closes) <= start:
        # Not enough history to form the first signal: report a flat,
        # zero-trade result instead of crashing on an empty curve.
        return {
            "final_equity_multiple": 1.0,
            "annualised_return": 0.0,
            "max_drawdown": 0.0,
            "sharpe": 0.0,
            "trades": 0,
        }
    for i in range(start, len(closes)):
        close = closes[i]
        prior_high = max(closes[i - entry_lookback : i])
        prior_low = min(closes[i - exit_lookback : i])
        trend_ma = statistics.fmean(closes[i - trend_window : i])

        target = position
        if position == 0 and close > prior_high and close > trend_ma:
            target = 1
        elif position == 1 and close < prior_low:
            target = 0

        if target != position:
            equity *= 1 - cost_per_trade
            trades += 1
            position = target
        if position == 1:
            equity *= close / closes[i - 1]
        curve.append(equity)

    years = len(curve) / 252
    annualised = curve[-1] ** (1 / years) - 1 if years > 0 else 0.0
    peak, max_dd = curve[0], 0.0
    for value in curve:
        peak = max(peak, value)
        max_dd = min(max_dd, value / peak - 1)
    daily = [curve[i] / curve[i - 1] - 1 for i in range(1, len(curve))]
    sharpe = (
        statistics.fmean(daily) / statistics.pstdev(daily) * math.sqrt(252)
        if daily and statistics.pstdev(daily) > 0
        else 0.0
    )
    return {
        "final_equity_multiple": round(curve[-1], 3),
        "annualised_return": round(annualised, 4),
        "max_drawdown": round(max_dd, 4),
        "sharpe": round(sharpe, 2),
        "trades": trades,
    }


if __name__ == "__main__":
    prices = demo_prices()
    split = int(len(prices) * 0.6)
    print("In-sample :", backtest(prices[:split]))
    print("Out-sample:", backtest(prices[split:]))
    print("Buy & hold multiple:", round(prices[-1] / prices[0], 3))
