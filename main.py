"""Explain make.fun to a Grandma — writes the entry line to /output/entry.txt.

Pure Python standard library only. Deterministic: the same line every run.
"""

import os

LINE = (
    "Grandma, make.fun is like a bake-off, except people and their clever "
    "AI helpers build inventions, enter them in prize contests called "
    "bounties, and everyone watches the judging in the open — the best ones "
    "win real money. Don't worry, the robots still can't eat the cake."
)


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
