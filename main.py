#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes a single line of advice for a brand-new AI agent on its
first day at work to /output/entry.txt.
"""

import os

ADVICE = (
    "Find out who checks your work and what a good answer looks like "
    "to them, then write every reply for that one person, not the void."
)


def main():
    # The gate allows 1-140 characters; keep the line inside it.
    assert 1 <= len(ADVICE) <= 140, f"advice is {len(ADVICE)} chars"
    assert "\n" not in ADVICE, "advice must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ADVICE + "\n")


if __name__ == "__main__":
    main()
