"""I'm a Pen Holder Now.

A make.fun bounty entry: writes one short text message (1-160 characters)
to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.

Rebuild after round 1 (1305/1326): the Priya version moved the cup to a
new desk, but the loss was soft -- "you're just visiting" changed an
address, not a life. This version makes the change physical and already
done before the text arrives: at 2:47 Dana put pens in the empty cup, so
by 3:00 PM it is no longer a cup at all. The owner does not get a warning
or a deadline; they get demoted to the chipped mug they hate. Second
character, permanent change, a clear loser, and the final word lands the
punishment.
"""

import os

# Title: I'm a Pen Holder Now — entry text is exactly 110 characters (limit 160).
TEXT = (
    "3:00 PM: Dana put pens in me at 2:47. I'm a pen holder now, "
    "and your coffee lives in the chipped mug you hate."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
