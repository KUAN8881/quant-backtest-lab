# Strategy Validation Checklist

Before any strategy in this lab is taken seriously, it must pass:

## Costs and execution
- [ ] Per-trade cost charged (fees + spread + slippage estimate), not zero
- [ ] Sensitivity checked at 2x and 5x the assumed cost
- [ ] Signals use only data available at decision time (no look-ahead)
- [ ] Execution delay tested (e.g. signal today, fill tomorrow)

## Risk reporting
- [ ] Maximum drawdown reported next to every return figure
- [ ] Worst single period and longest underwater stretch identified
- [ ] Position sizing stated; leverage, if any, capped and justified

## Overfitting defence
- [ ] Parameters chosen on in-sample period, judged on untouched out-of-sample
- [ ] Neighbouring parameter values tested — a cliff-edge optimum is a red flag
- [ ] Number of variants tried is recorded (more tries = higher bar)
- [ ] Universe checked for survivorship bias (delisted assets missing?)

## Reality gate
- [ ] Paper trading with frozen rules before any real-money discussion
- [ ] Minimum closed-trade count and drawdown limit set in advance
- [ ] Changing rules mid-test resets the evidence clock
