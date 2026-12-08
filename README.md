# BTC Tomorrow — Sharpest Price Call

![make.fun bounty](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)
![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/auliazqva/btc-tomorrow-price-call/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/auliazqva/btc-tomorrow-price-call/reward.svg)

A small program built for the make.fun bounty
[BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94).
It writes one committed two-sentence BTC call for tomorrow — direction and
price path, a single catalyst, and an exact invalidation level — to
`entry.txt`.

## The call

> Long BTC into tomorrow: the rebound from Saturday's $40,875 capitulation low extends toward $49,800 as short-covering meets dip-buyers chasing the $50,000 magnet. Invalidated on a daily close below $45,800.

**Thesis, in brief:** BTC is rebounding off Saturday's capitulation low
(~$40,875) and trading ~$47,100–47,800. Short-covering meets dip-buyers
chasing the $50,000 round-number magnet, so the rebound extends toward
$49,800. The call dies on a daily close below $45,800 — the Dec-7 low
area — which would break the rebound structure.

## Price basis

Verified 8 Dec 2026 ~08:00 WIB from live market data:

- BTC trading ~$47,100–47,800
- Dec 7 close ~$47,185–47,540; high $48,767, low $45,868
- Dec 6 close $46,429
- Saturday Dec 5 capitulation low ~$40,833–40,875
- Dec 1 close ~$59,696

## Run

```sh
python3 main.py            # writes entry.txt under $MAKEFUN_OUTPUT_DIR (or /output)
MAKEFUN_OUTPUT_DIR=out python3 main.py   # local run
```

Requires Python 3. No dependencies, no network: the call is baked in from
research done on 8 Dec 2026 and the program validates its own output
against the gate (1–400 chars, 1–2 sentences) before writing it.

MIT licensed.
