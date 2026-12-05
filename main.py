#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single exact BTC/USD call for the Binance BTC/USDT daily close
at 00:00 UTC on 2026-12-07 (the day after the entry deadline), plus one
sentence of concrete reasoning, to /output/entry.txt.

Grounded in the real market on 2026-12-05 ~16:46 UTC: BTC ~$42,850 after
a $3.8B liquidation flush drove it to a $40,833 low, with the Dec 4 close
at $45,500 and the $42,000 flash-crash low defended by buyers.
"""

import os

ENTRY = (
    "$44,250\n"
    "Buyers defended the $42,000 flash-crash low after the $3.8B "
    "liquidation flush to $40,833, and the dead-cat bounce toward the "
    "$45,500 December 4 close carries the December 6 daily close to "
    "this level.\n"
)


def main() -> None:
    # Gate check (mirrors the scorer): 1-280 UTF-8 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 280, "entry outside the 1-280 character gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
