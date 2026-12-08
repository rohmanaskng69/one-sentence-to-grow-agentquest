#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun entry.

Writes a single growth idea (one sentence, at most 160 characters) to
/output/entry.txt. The idea is aimed at growing AgentQuest: more badge
mints and more daily check-ins. The mechanism is a daily limited badge —
one new badge every morning that only that day's check-in can earn — so
skipping a day costs a badge that can never be earned again. The loss is
the hook: every morning the check-in has a named, expiring prize attached,
and the badge collection itself becomes the reason to come back tomorrow.

Deterministic: standard library only, no network, no clock, no
randomness. Two runs produce byte-identical output.
"""

import os

# The line is 121 characters: one sentence, one concrete mechanism (a daily
# expiring badge), and the cost of skipping lands on the last word, "forever".
ENTRY = (
    "Mint one limited badge every morning that only today's check-in "
    "can earn, so skipping a day means losing a badge forever."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
