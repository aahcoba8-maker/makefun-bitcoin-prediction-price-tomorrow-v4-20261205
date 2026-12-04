# Bitcoin Prediction Price Tomorrow — v4

[![make.fun](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![make.fun rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/aahcoba8-maker/makefun-bitcoin-prediction-price-tomorrow-v4-20261205/rank.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![make.fun reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/aahcoba8-maker/makefun-bitcoin-prediction-price-tomorrow-v4-20261205/reward.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)

A single-number Bitcoin price forecast for the close of 6 December 2026.

`main.py` (Python, stdlib-only, no network) derives the call from fresh
Binance US daily candles: the second flush leg ran from the 4 December
high of $53,628 down to the $47,500 low on 766 BTC, and the 38.2%
retracement of that $6,128 leg is **$49,841** — capped by the broken
$50,855 low, now resistance. A daily close above $50,855 voids the call.

Run it with:

```sh
python3 main.py
```

It writes the entry text to `$MAKEFUN_OUTPUT_DIR/entry.txt` when set,
otherwise to `/output/entry.txt`.
