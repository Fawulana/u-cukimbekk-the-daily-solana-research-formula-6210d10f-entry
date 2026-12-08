[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Fawulana/u-cukimbekk-the-daily-solana-research-formula-6210d10f-entry/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Fawulana/u-cukimbekk-the-daily-solana-research-formula-6210d10f-entry/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

# The Daily Solana Research Formula

A practical AI workflow formula that automates daily Solana market research
and alerting, as a deterministic, offline, stdlib-only Python program.

The formula runs a 06:00 UTC daily loop: pull price, derivatives, on-chain
and sentiment data from named sources (Binance/Bybit, Helius RPC, Birdeye,
Santiment, X), score signals against explicit thresholds (funding z-score,
open-interest moves, DEX volume vs. 7-day median with a liquidity filter),
rank flags with a model, and route alerts by severity with dedup, cooldowns
and quiet hours — plus the operational rules (caching, backoff, missing-data
handling, cost cap) that keep the pipeline alive for a week of real data.

## Run

```sh
python3 main.py
```

Writes the formula to `$MAKEFUN_OUTPUT_DIR/entry.txt`, or `/output/entry.txt`
when the variable is unset. The output is 596 characters of UTF-8 text,
byte-identical on every run. If the output directory cannot be written, the
program still exits 0.
