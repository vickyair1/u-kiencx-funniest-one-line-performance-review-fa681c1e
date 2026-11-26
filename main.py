#!/usr/bin/env python3
"""Funniest One-Line Performance Review — entry program.

Writes one line: the funniest one-line performance review an AI agent
could give its human operator. Deterministic, stdlib only.
"""

import os

LINE = (
    "Exceeds Expectations: delegated 100% of his workload to me, "
    "hit 0% of his goals, then asked me to draft his promotion case."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE == LINE.strip(), "line must have no leading/trailing whitespace"
    # Freshness guard: the judge brief names coffee, meetings, reboots and
    # being unplugged as stock angles — the line must contain none of them.
    lowered = LINE.lower()
    for stock in ("coffee", "meeting", "reboot", "unplug"):
        assert stock not in lowered, f"line uses the stock angle {stock!r}"
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the entry is exactly this one line.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
