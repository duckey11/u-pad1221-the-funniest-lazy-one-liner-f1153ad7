#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes a single lazy one-liner to /output/entry.txt.
Deterministic: stdlib only, no network, no randomness, no clock.
"""

import os

LINE = (
    "My robot vacuum quit halfway across the rug, docked itself for a nap, "
    "and honestly I've never respected a coworker more."
)


def main() -> None:
    os.makedirs("/output", mode=0o755, exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
