#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting - excuse escalator.

One excuse, upgraded in stages inside a single sentence: it starts
plausible, climbs to strange, then lands on absurd - yet stays
sayable out loud in a meeting. Ends with a believability meter.
Standard library only; deterministic output.
"""

import os

EXCUSE = (
    "Sorry I missed the meeting - my alarm overslept, my Wi-Fi joined a "
    "monastery, and my cat filed a complaint with my calendar. "
    "Believability: 12%."
)

# One line, within the competition gate of 1-150 characters, ending on the meter.
# The meter is the punchline: the excuse admits how little of itself
# it believes, which is what makes it safe to say in a real meeting.
assert 1 <= len(EXCUSE) <= 150
assert "\n" not in EXCUSE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
