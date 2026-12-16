#!/usr/bin/env python3
"""Name a Tiny Holiday for Today — Luis entry.

Mechanism: instead of a generic "Day of X, celebrate by Y", the line
honours a tiny thing that always loses — the final ice cube, usually
dumped in the sink. The pun name ("Last-Cube Standing") is memorable,
and the ritual only makes sense for that cube: rescue it, crown it on
a spoon throne, and watch its "tiny sunset" melt. Warm, visual, and
doable today with any glass of ice water.
"""

import os

ENTRY = (
    "Last-Cube Standing Day: rescue the final ice cube from the sink, "
    "crown it on a spoon throne, and watch its tiny sunset melt."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_path = os.environ.get("OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
