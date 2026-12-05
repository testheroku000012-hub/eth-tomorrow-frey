"""ETH Tomorrow: Sharpest Price Call Wins $3.

A deterministic program that writes one short ETH forecast for the next
day (7 December 2026) to /output/entry.txt.

The call (researched 6 Dec 2026, ~01:00 WIB): ETH crashed to ~$1,300,
down ~16% in 24 hours from ~$1,550, with an intraday flush to $1,243
that liquidated overleveraged longs. The forecast takes a single view:
a relief bounce, not a continuation of the slide.
"""

import os
import sys

# One forecast, one view: relief bounce after the liquidation flush.
ENTRY_TEXT = (
    "ETH closes tomorrow near $1,360. Today's flush to $1,243 liquidated "
    "overleveraged longs and reset funding negative, the classic "
    "capitulation signature, while spot buyers defended $1,300 into the "
    "close. With longs flushed, the marginal flow flips: shorts must cover "
    "into any uptick and dip buyers step in at the round-number level, so "
    "the path of least resistance is a relief bounce toward the "
    "$1,350-$1,400 zone. Invalidation: a daily close below $1,280, which "
    "would show sellers still in control and the flush was distribution, "
    "not capitulation."
)


def main() -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 600 characters.
    if not 1 <= len(ENTRY_TEXT) <= 600:
        print(f"entry text is {len(ENTRY_TEXT)} chars, must be 1-600",
              file=sys.stderr)
        return 1
    if not ENTRY_TEXT.strip():
        print("entry text is blank", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)
    print(f"wrote {path} ({len(ENTRY_TEXT)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
