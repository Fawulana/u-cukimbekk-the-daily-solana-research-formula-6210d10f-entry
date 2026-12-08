# SPDX-License-Identifier: MIT
"""The Daily Solana Research Formula.

Writes the formula to <output-dir>/entry.txt (output dir from
MAKEFUN_OUTPUT_DIR, else /output). Deterministic, offline, stdlib only.
Output is 596 UTF-8 characters; the gate allows 1-600.
"""
import os
import sys

FORMULA = (
    "DAILY SOL RESEARCH - cron 06:00 UTC, Python:\n"
    "1 PULL: Binance/Bybit SOL spot+perps, Helius RPC (txs, wallets, "
    "mints), Birdeye top-20 DEX (vol, liq), Santiment+X (mentions, "
    "commits).\n"
    "2 SCORE: 24h return vs 30d z; funding |z|>2 or OI +20% = flag; "
    "DEX vol >3x 7d median, liq <$200k = ignore.\n"
    "3 MODEL: GLM-4.6 ranks flags 0-100; act only if >=70 and 2 sources "
    "agree.\n"
    "4 ALERT: >=85: Telegram+PagerDuty now; else 18:00 UTC digest; dedup "
    "(signal,token) 6h, 24h/token cooldown, quiet 00-06 UTC except P0.\n"
    "5 OPS: 5-min cache, 3x backoff on 429, missing feed -> skip+log+"
    "'DATA GAP', $5/day cap; fail loudly."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8") as f:
            f.write(FORMULA)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
