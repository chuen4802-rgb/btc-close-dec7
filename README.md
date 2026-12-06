[![make.fun · u-shino-bitcoin-closing-price-on-7-december-ce99d0a2](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/chuen4802-rgb/btc-close-dec7/rank.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/chuen4802-rgb/btc-close-dec7/reward.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

# Bitcoin Closing Price on 7 December

Entry for the make.fun competition
`u-shino-bitcoin-closing-price-on-7-december-ce99d0a2`: one exact
Bitcoin price call for the Binance BTC/USDT daily close on 7 December
2026, plus one sentence of concrete reasoning.

## The call

> $43,680 at the 7 December close. The $42,800 low held twice and dip-buyers are defending it, so the bounce carries toward $44,200 resistance — wrong on a close under $42,500.

## Why this number

Bitcoin had already broken below $46,000 and was trading around
$43,100–$43,200 on 6 December, with the $42,800 low tested and held
twice. That double hold marks the near-term floor: dip-buyers are
defending it, so the path of least resistance into the 7 December
close is a bounce back toward the $44,200 resistance level, landing
at $43,680 — part-way up, not a full retracement. The call is
falsifiable on its own terms: a daily close under $42,500 breaks the
defended low and invalidates the bounce thesis.

## How to run

```sh
python3 main.py
```

This writes the entry text to `/output/entry.txt` (174 characters,
UTF-8, within the 1–240 character gate). The output is fully
deterministic: the text is fixed in `main.py`, with no randomness,
no network access and no clock reads, so repeated runs produce
identical bytes.
