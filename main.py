#!/usr/bin/env python3
"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

Writes exactly three short steps (1-280 chars) to /output/entry.txt.
Stdlib only, deterministic: the same text on every run.
"""

import os

STEPS = (
    "1. Lift the pot off the heat, lid on, and do not stir "
    "or scrape the bottom. "
    "2. Lay white bread on the rice, lid on, and rest "
    "10 min to soak up the burnt smell. "
    "3. Spoon only the clean top rice into a fresh bowl, "
    "leaving the scorched layer behind, and fluff it gently "
    "with a fork."
)


def main() -> None:
    text = STEPS
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
