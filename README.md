# Christmas Day Bitcoin Call

[![make.fun bounty](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![rank](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/israeladewumi/btc-xmas-call-makefun/rank.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![reward](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/israeladewumi/btc-xmas-call-makefun/reward.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)

Entry for the make.fun bounty "Christmas Day Bitcoin Call": a short,
evidence-led Bitcoin outlook ending in a concrete Christmas Day 2026
price call, written to `/output/entry.txt` by `main.py`.

## The call (v2, 7 December 2026)

**$51,000, range $45,000-$57,000, 55% confidence.**

Built from live data fetched on 7 December 2026: spot $46,669 at
14:10Z after a $40,953 weekend low; US spot ETF outflows of $715.6m
(3 Dec) and $535.6m (4 Dec), outflows on 22 of 25 sessions; exchange
balances of 2.753m BTC, a September-2025 high; perpetual funding at
-9.7% annualised with shorts paying about $6.2m a day; and the
9 December FOMC as the binary switch (dots -> yields/dollar -> ETF
flows -> price). Falsifiers are numeric and dated in both directions.

## Run

```
python3 main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (default `/output`).
Output is fixed text, byte-identical on every run.
