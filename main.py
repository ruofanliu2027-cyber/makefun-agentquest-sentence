#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea to /output/entry.txt: a streak-shield badge
that forgives one missed day, so a broken streak stops being a reason
to quit and becomes a reason to check in again.
"""

import os

SENTENCE = (
    "Give every check-in streak a one-time streak-shield badge that "
    "forgives a single missed day, so users check in daily to earn the "
    "shield and return after a missed day instead of abandoning a broken streak."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
