# Cost and parameter sensitivity (demo data)

Run 2026-12-28 on the synthetic `demo_prices()` series (1,500 bars,
seed 42). This checks the engine's behaviour under different costs and
lookbacks — synthetic data proves nothing about real markets, and none
of these numbers is a performance claim.

## Transaction cost (entry 30 / exit 10 / trend 200)

| Cost per trade | Final equity × | Annualised | Max drawdown | Sharpe | Trades |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0.00% | 1.650 | 10.19% | −6.94% | 0.91 | 36 |
| 0.05% | 1.620 | 9.81% | −6.94% | 0.88 | 36 |
| 0.10% | 1.591 | 9.42% | −6.94% | 0.85 | 36 |
| 0.20% | 1.535 | 8.66% | −6.94% | 0.79 | 36 |
| 0.50% | 1.377 | 6.40% | −7.54% | 0.60 | 36 |
| 1.00% | 1.149 | 2.73% | −11.80% | 0.27 | 36 |

Reading: at 36 position changes, cost is a first-order term, not a
footnote — a 1% per-trade cost removes most of the demo edge. Any
real-data version must state its cost assumption next to its return.

## Lookback sensitivity (cost 0.10% per trade)

| Entry / exit | Final equity × | Annualised | Max drawdown | Sharpe | Trades |
| --- | ---: | ---: | ---: | ---: | ---: |
| 20 / 10 | 1.610 | 9.68% | −13.06% | 0.81 | 48 |
| 20 / 20 | 1.163 | 2.98% | −23.94% | 0.24 | 32 |
| 30 / 10 | 1.591 | 9.42% | −6.94% | 0.85 | 36 |
| 30 / 20 | 1.203 | 3.65% | −16.43% | 0.30 | 26 |
| 55 / 10 | 1.448 | 7.44% | −8.92% | 0.76 | 26 |
| 55 / 20 | 1.125 | 2.31% | −13.74% | 0.21 | 22 |

Reading: the exit lookback dominates drawdown on this series — a
slower exit (20 vs 10) roughly doubles-to-triples maximum drawdown
while lowering return. Picking the best cell after seeing all six
would be overfitting; the table exists to show fragility, not to
select parameters.

## Reproduce

```bash
python strategies/breakout_trend.py
python tests/test_breakout_trend.py
```
