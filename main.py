#!/usr/bin/env python3
"""What your phone battery really thinks of you, at 3%.

One deadpan line, 25 words or fewer, written to /output/entry.txt
with a ./entry.txt fallback when /output does not exist.
"""

import os

LINE = (
    "I survived your ex's 2am voice notes and 400 screenshots of soup; "
    "at 3%, I'm not dying, I'm choosing peace."
)


def main() -> None:
    words = LINE.split()
    assert 1 <= len(words) <= 25, len(words)
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{len(words)} words, {len(LINE)} chars -> {path}")
    print(LINE)


if __name__ == "__main__":
    main()
