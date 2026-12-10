#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact SOL/USD price call
for tomorrow (Fri 11 Dec 2026) plus the single catalyst behind it.
Stdlib only, no network, deterministic.
"""

import os

LINE = (
    "SOL drops to $58.50 tomorrow as ETF sellers fade the bounce off $52 "
    "after its $61.96 rejection, with Tuesday's $12.22M outflow draining bids."
)
# Grounding (10 Dec 2026, 07:06 AEDT): SOL $61.59 on CoinGecko, +2.6% in 24h,
# rejected at $61.96 earlier in the week after bouncing ~14% off the $52.10 low.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
