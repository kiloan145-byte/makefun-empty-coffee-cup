"""Custody Battle.

A make.fun bounty entry: writes one short text message (1-160 characters)
to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.

Rebuild after round 2 (764/1608): the pen-holder version reported a loss
that had already happened, so Greg had nothing left to do and no reason
to panic. This version puts the mug back in the fight: empty since noon,
it begs Greg for a refill right now, and backs the begging with a custody
threat -- refill me, or Dana gets custody of the good mug and Greg is
demoted to the chipped mug from HR. Second characters (Greg, Dana, HR),
a permanent change on the table (custody), a clear loser (Greg, stuck
with the chipped mug), and the final word is the ultimatum itself:
Choose.
"""

import os

# Title: Custody Battle — entry text is exactly 109 characters (limit 160).
TEXT = (
    "3 PM. Empty since noon. Greg, refill me now or Dana gets custody "
    "and you get the chipped mug from HR. Choose."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
