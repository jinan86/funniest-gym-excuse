#!/usr/bin/env python3
"""The Funniest Gym Excuse — make.fun bounty entry.

Writes a single line — the funniest excuse for skipping the gym today —
to /output/entry.txt. Deterministic, stdlib only, no network.
"""

import os

EXCUSE = (
    "Skipping the gym today because my cat fell asleep on my only clean "
    "workout shirt, and in this house disturbing a sleeping cat is a crime."
)


def main() -> None:
    # The gate allows 1-200 characters; this bounty brief caps it at 140.
    assert 1 <= len(EXCUSE) <= 140, f"excuse is {len(EXCUSE)} chars"
    assert "\n" not in EXCUSE, "excuse must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
