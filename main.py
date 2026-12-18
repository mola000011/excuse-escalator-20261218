#!/usr/bin/env python3
"""Entry: The Funniest Excuse for Missing a Meeting (v2).

Writes the final one-sentence excuse (20 words, 115 chars) plus a
trailing newline to /output/entry.txt. Stdlib only, no arguments,
works from any working directory.
"""

import os

TEXT = "Sorry I missed the meeting: my alarm overslept, my Wi-Fi joined a monastery, and my cat filed a calendar complaint."
# Exactly one sentence, exactly 20 words; do not add or remove words,
# do not change punctuation — the text above is the final v2 verbatim.

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
