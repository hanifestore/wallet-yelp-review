#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes one line (1-199 characters) to /output/entry.txt.

Judge checklist (from the bounty brief):
1. A Yelp-style review in which the wallet rates its owner, with
   star-rating energy and one specific impulse buy.
2. The joke lands: setup and sting in one breath.
3. The wallet's own tired first-person voice, put-upon and fond.
4. Specific to this one owner: an amount, a time, an address.
5. A fresh angle, not a stock line about being empty or swiped.

In-window revision (13 Dec, after opening): the draft buried the
absurdity and left the reader to infer there is no kayak. The
revision says it outright, moves the 2:14 a.m. timestamp to the
front where the impulse lives, and keeps the receipt as the
wallet's one appreciated asset.
"""

import os

LINE = (
    "Two stars. At 2:14 a.m. he bought an $89.99 kayak paddle; "
    "we live in a fourth-floor studio with no kayak. "
    "I keep the receipt — it's the only thing in me that appreciated."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    assert LINE.startswith("Two stars."), "star-rating energy up front"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"{len(LINE)} chars")


if __name__ == "__main__":
    main()
