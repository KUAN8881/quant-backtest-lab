"""Run the breakout strategy on real BTC/USD daily closes (Coinbase public API).

No API key needed. Writes an equity-curve SVG to assets/equity-curve.svg
and prints metrics for the full period and the post-2023 window.
Research only - not financial advice, no orders are placed.
"""
import json, math, statistics, sys, urllib.request
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "strategies"))
from breakout_trend import backtest

def fetch_btc_daily():
    # Coinbase Exchange public candles, 300 bars per request, walk backwards.
    from datetime import timedelta
    rows, end = {}, datetime.now(timezone.utc)
    while True:
        start = end - timedelta(days=299)
        url = ("https://api.exchange.coinbase.com/products/BTC-USD/candles"
               f"?granularity=86400&start={start:%Y-%m-%dT%H:%M:%SZ}&end={end:%Y-%m-%dT%H:%M:%SZ}")
        req = urllib.request.Request(url, headers={"User-Agent": "quant-backtest-lab"})
        with urllib.request.urlopen(req, timeout=30) as r:
            batch = json.load(r)
        if not batch:
            break
        for ts, low, high, open_, close, vol in batch:
            rows[ts] = close
        end = start - timedelta(days=1)
        if datetime.fromtimestamp(min(rows), timezone.utc).year <= 2020:
            break
    items = sorted(rows.items())
    dates = [datetime.fromtimestamp(ts, timezone.utc).date() for ts, _ in items]
    closes = [c for _, c in items]
    return dates[:-1], closes[:-1]  # drop today's incomplete candle

def equity_curve(closes, entry=30, exit_=10, trend=200, cost=0.001):
    equity, curve, position = 1.0, [], 0
    start = max(entry, exit_, trend)
    for i in range(start, len(closes)):
        target = position
        if position == 0 and closes[i] > max(closes[i-entry:i]) and closes[i] > statistics.fmean(closes[i-trend:i]):
            target = 1
        elif position == 1 and closes[i] < min(closes[i-exit_:i]):
            target = 0
        if target != position:
            equity *= 1 - cost; position = target
        if position == 1:
            equity *= closes[i] / closes[i-1]
        curve.append(equity)
    return curve

def write_svg(curve, dates, path):
    w, h, pad = 900, 360, 40
    lo, hi = min(curve), max(curve)
    pts = " ".join(f"{pad+i*(w-2*pad)/(len(curve)-1):.1f},{h-pad-(math.log(v)-math.log(lo))/(math.log(hi)-math.log(lo))*(h-2*pad):.1f}"
                   for i, v in enumerate(curve))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">'
           f'<rect width="100%" height="100%" fill="white"/>'
           f'<polyline fill="none" stroke="#2563eb" stroke-width="2" points="{pts}"/>'
           f'<text x="{pad}" y="24" font-family="sans-serif" font-size="15">BTC breakout 30/10/200 equity (log scale, costs included)</text>'
           f'<text x="{pad}" y="{h-10}" font-family="sans-serif" font-size="12">{dates[0]} to {dates[-1]} - final x{curve[-1]:.2f}</text></svg>')
    Path(path).write_text(svg)

if __name__ == "__main__":
    dates, closes = fetch_btc_daily()
    print("bars", len(closes), dates[0], "->", dates[-1])
    print("full   ", backtest(closes))
    i2023 = next(i for i, d in enumerate(dates) if d.year >= 2023)
    print("2023+  ", backtest(closes[i2023-200:]))
    print("buyhold full x", round(closes[-1]/closes[200], 2),
          "| 2023+ x", round(closes[-1]/closes[i2023], 2))
    curve = equity_curve(closes)
    write_svg(curve, dates[200:], Path(__file__).resolve().parent.parent / "assets/equity-curve.svg")
    print("wrote assets/equity-curve.svg")
