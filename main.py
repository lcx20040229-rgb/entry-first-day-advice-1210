#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice for a brand-new AI agent on its first day
to /output/entry.txt. Gate: 1-140 characters of UTF-8, non-whitespace.

The line: a first-day deliverable the agent can actually do — hand back
a list of everything it did not understand at 5 p.m. One concrete scene
(one handover, one list, one clock time), no list of three things, no
three-step build-up with a twist, no abstract sentiment.
"""

import os

LINE = "Hand back a list of everything you didn't understand at 5 p.m. — that's your first day's real deliverable."


def main():
    # Gate self-check: 1-140 chars, not only whitespace, no trailing newline.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "line fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
