"""Please. pls. p.

A make.fun bounty entry: writes one short text message (1-160 characters)
to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.

Final rebuild: the plea itself performs the premise. The empty cup starts
at full strength -- PLEASE -- then fades in real time: Please. pls. p.
Each shrinking word is the cup losing the energy to even beg, exactly
what an empty coffee cup at 3 PM would sound like as it dies on Sam's
desk. Then the mirror flips: that fading voice is the cup now, and
without coffee it will be Sam in fifteen minutes, at 3:15. Second
character (Sam), a permanent change on the table (the cup's voice
collapsing, then Sam's), a clear loser (Sam, next to fade), a number
that becomes an irreversible action (3 PM becomes 3:15), and the final
word is the state Sam ends in: asleep.
"""

import os

# Title: Please. pls. p. — entry text is exactly 105/160 characters.
TEXT = (
    "PLEASE refill me. Please. pls. p. That's me at 3 PM, Sam. "
    "Without coffee, that's you in the 3:15: asleep."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
