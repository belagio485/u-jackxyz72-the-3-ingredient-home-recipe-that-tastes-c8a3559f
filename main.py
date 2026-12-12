#!/usr/bin/env python3
"""One-line entry: the 3-ingredient home recipe that tastes expensive.

Writes a single line (at most 160 characters) to /output/entry.txt:
three ingredients named, plus the one small trick that makes it taste
like fine dining. Deterministic: the same line on every run.
"""

import os

LINE = (
    "Browned butter, miso, and spaghetti \u2014 toss the pasta in the "
    "foaming butter, whisk in the miso, finish with lemon zest; "
    "tastes like a $40 trattoria plate."
)


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 160, f"entry is {len(line)} chars, gate is 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to /output/entry.txt")
    print(line)


if __name__ == "__main__":
    main()
