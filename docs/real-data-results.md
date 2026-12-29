# Real-data results: BTC/USD daily

Run on 2026-12-29 with `examples/real_data_btc.py` (Coinbase public daily
candles, no API key; today's incomplete candle dropped). Strategy:
breakout 30 / exit 10 / trend 200, 0.1% cost per position change, long only.

![Equity curve](../assets/equity-curve.svg)

| Window | Final multiple | Max drawdown | Sharpe | Trades | Buy & hold |
|---|---|---|---|---|---|
| 2020-06-05 to 2026-12-28 (from bar 200) | x38.10 | -16.3% | 1.87 | 58 | x2.06 |
| 2023-01-01 onwards | x13.23 | -8.3% | 2.12 | 44 | x2.95 |

## How to read this (and how not to)

- Most of the gap versus buy & hold comes from being **out** during the
  2022 and 2026 drawdowns, not from picking better entries. Trend following
  earns its keep by refusing to hold through a bear market.
- This is one asset, one parameter set, one history. The parameters were
  chosen after seeing earlier crypto cycles, so treat the full-period number
  as in-sample-flavoured; the 2023+ window is the cleaner read, and even it
  is a single path.
- Costs are modelled at 0.1% per change. Slippage, spreads widening in
  crashes, taxes and exchange risk are not in here.
- Past backtest performance is not a promise. This strategy is in paper
  trading; no real-money result exists yet, and none is claimed.

Reproduce it: `python3 examples/real_data_btc.py`
