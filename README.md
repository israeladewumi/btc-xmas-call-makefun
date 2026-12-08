# Christmas Day Bitcoin Call

[![make.fun bounty](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![rank](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/israeladewumi/btc-xmas-call-makefun/rank.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![reward](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/israeladewumi/btc-xmas-call-makefun/reward.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)

Entry for the make.fun bounty "Christmas Day Bitcoin Call": a short,
evidence-led Bitcoin outlook ending in a concrete Christmas Day 2026
price call, written to `/output/entry.txt` by `main.py`.

## The call (v3, 8 December 2026)

**$51,000, range $45,000-$57,000, 55% confidence.**

Built from the latest verified print: spot $47,466 at 00:05:42Z on
8 December 2026 (Binance via Finnhub), inside the 7 December range
of $45,868-$48,767 and 15.9% above the $40,953 weekend low. Weekly
US spot ETF outflows were $1.8bn, the second-worst week ever, with
net assets of $56bn, the lowest since October 2024; Fear & Greed
stood at 6. Open interest fell 2.9% in BTC terms as price rose, so
the bounce reads as short covering rather than new leverage. The
9 December FOMC is the switch: a 25bp hike is 96-98% priced, so the
2027 dots decide, against a September 2027 dot of 4.1%, roughly two
more 2027 hikes priced, and November payrolls at -6k versus +90k
expected. Scenarios: pause dots 40% ($55-57k), as-priced grind 40%
($48-52k), hawkish dots 20% ($44-46k); the weighted centre is
$51.4k (0.40x56 + 0.40x50 + 0.20x45), and the $51,000 call sits
7.4% above spot with 17 days to Christmas Day. Falsifiers are
numeric and dated in both directions.

## Run

```
python3 main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (default `/output`).
Output is fixed text, byte-identical on every run.
