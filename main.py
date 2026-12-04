#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line — make.fun entry.

Writes one line (1-240 chars) to /output/entry.txt: a named person,
an exact split of the $25, a priced service, a target figure, a
fallback if the first attempt pays nothing, and a day-7 escalation
that reinvests the winnings instead of stopping.
"""

import os

ENTRY = (
    "Maria spends $25 on a $9 squeegee, $6 bucket, $5 soap, $5 flyers; "
    "washes 4 cars at $15 each Saturday for $60, and if no one books "
    "she cleans shop windows free for tips \u2014 on day 7 she turns "
    "the $60 into 200 flyers and 10 pre-booked cars."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    # The $25 split must add up exactly: 9 + 6 + 5 + 5 = 25.
    assert 9 + 6 + 5 + 5 == 25
    # 4 cars x $15 must equal the stated $60 target.
    assert 4 * 15 == 60
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
