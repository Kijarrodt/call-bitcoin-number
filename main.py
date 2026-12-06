#!/usr/bin/env python3
"""Call the Bitcoin number.

Generates the single-line entry for the make.fun bounty
"Call the Bitcoin number" and writes it to /output/entry.txt
(UTF-8, no trailing newline, mode 0644).

The call: a definite Bitcoin price for 00:00 UTC on 8 December 2026,
plus one sentence of reasoning. Researched 6 December 2026: BTC was
trading around $43,700-44,200 after a brutal week (down ~27% in 7 days;
3 Dec close $52,853, 4 Dec intraday low $42,000, 5 Dec close ~$45,028,
per Finnhub/Binance daily candles). The call sits just below the
4 December low: the liquidation cascade keeps unwinding leveraged
longs into thin weekend liquidity, with no catalyst for a bounce.
Whether the number turns out right is never scored; the reasoning
is the entry.

Stdlib only. Run with: python3 main.py
"""

import os
import stat

LINE = (
    "Bitcoin: $42,800 at 00:00 UTC on 8 December 2026, because the "
    "liquidation cascade that drove it from $52,853 to a $42,000 low "
    "on 4 December keeps unwinding leveraged longs into thin weekend "
    "liquidity with no catalyst for a bounce."
)

MAX_LEN = 280
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """The entry must be exactly one line of 1-280 characters."""
    if not 1 <= len(line) <= MAX_LEN:
        raise ValueError(
            f"entry must be 1-{MAX_LEN} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # 230 characters: comfortably inside the limit, nothing to trim.


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
