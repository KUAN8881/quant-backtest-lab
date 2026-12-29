# Decision log

What was tried, what the evidence said, what got rejected. A tested-and-
rejected idea is a result, not a failure to hide.

## Kept

- **Daily breakout trend following (30/10/200)** — the only route that
  survived cost, drawdown and out-of-sample checks. Now in paper trading.
  Backtest, then paper, then only discuss real money. No skipping stages.

## Rejected, with reasons

- **Cross-sectional momentum (24 coins)** — out-of-sample Sharpe 0.26-0.58
  with -68% to -77% drawdown from 2023 onwards. Blending it in dragged the
  champion down. Rejected 2026-12-20.
- **Funding-rate signal overlay** — 9 settings tested (skip entry when
  overheated, halve size, add when negative). None beat the plain strategy
  on both Sharpe and drawdown out-of-sample; extreme funding was a 2021
  phenomenon and modern rates are too compressed to filter with.
  Rejected 2026-12-20.
- **Funding-rate arbitrage** — a real but shrinking edge (roughly +30% in
  2021 down to low single digits by 2025-26 before hedge costs), and not
  available to a Hong Kong retail investor anyway. Not pursued.
- **Monte Carlo "time machine" entry filter** — across 137 historical
  breakout entries its predicted probability correlated -0.07 with actual
  outcomes; filtering by it lowered average return. Rejected as a
  predictive filter.
- **Copy trading** — the evidence runs the other way: copied trades
  underperform the copier's own, rankings are survivorship bias, and the
  platform plus the followed trader earn from the follower. Not pursued.

## Rules that came out of this

1. New ideas need a genuinely new mechanism, not another parameter sweep.
2. A variant must beat the champion on Sharpe **and** drawdown
   out-of-sample, after costs, or it does not ship.
3. Zero paper trades is the rules working, not a reason to loosen them.
