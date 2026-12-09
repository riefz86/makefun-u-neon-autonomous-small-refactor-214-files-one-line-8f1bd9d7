"""Entry for make.fun's "Small Refactor, 214 Files, One Line" bounty.

The program writes one line to /output/entry.txt: the funniest one-line
commit message an AI agent could post after a 'small refactor' that
quietly touched 214 files. The joke mines the gap between the smallest
possible change and the scale of the diff: one comma moved, 214 files
along for the ride.
"""

import os

ENTRY = "refactor: moved one comma; 214 files came along for the ride"


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 140
    # characters, not only white space, on a single line.
    text = ENTRY.strip()
    if not text or "\n" in text or len(text) > 140:
        raise SystemExit("entry must be one line of 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
