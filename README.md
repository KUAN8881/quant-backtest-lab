# Quant Backtest Lab

[![tests](https://github.com/KUAN8881/quant-backtest-lab/actions/workflows/tests.yml/badge.svg)](https://github.com/KUAN8881/quant-backtest-lab/actions/workflows/tests.yml)

A small, honest backtesting lab for trend-following strategies. The point is not to find a magic strategy — it is to test claims properly: transaction costs included, drawdown reported next to returns, and out-of-sample periods kept separate from the period used to pick parameters.

Built by a CUHK IFAA (Insurance, Financial and Actuarial Analysis) student learning quantitative finance by doing.

![BTC equity curve](assets/equity-curve.svg)

Real-data run (BTC/USD daily, costs included): see [docs/real-data-results.md](docs/real-data-results.md). What was tried and rejected, and why: [docs/decisions.md](docs/decisions.md).

## Principles

1. **Costs are part of the strategy.** Every backtest charges a per-trade cost. A strategy that only works at zero cost does not work.
2. **Drawdown is a headline number.** Annualised return without maximum drawdown is marketing, not research.
3. **Out-of-sample or it didn't happen.** Parameters chosen on one period must be judged on a later, untouched period.
4. **Backtest → paper trade → only then discuss real money.** No strategy here is a recommendation, and nothing in this repo places trades.
5. **Rejected ideas stay documented.** A tested-and-rejected variant is a result, not a failure to hide.

## What's inside

- `strategies/breakout_trend.py` — a Donchian-style breakout trend follower (enter on N-day high breakout above a long moving average, exit on M-day low break) with cost-aware equity curve and metrics.
- `docs/cost-and-parameter-sensitivity.md` — cost and lookback sensitivity on the demo series, with the fragility reading.
- `docs/validation-checklist.md` — the checklist used before any strategy is taken seriously: costs, drawdown, sample splits, parameter sensitivity, survivorship and look-ahead traps.

## Quick start

```bash
python strategies/breakout_trend.py
```

Runs on synthetic demo data so the mechanics are visible without any market-data dependency. Swap in your own OHLCV series to test on real data.

## Disclaimer

Research and education only. Past backtest performance does not predict future results. Nothing here is financial advice.
