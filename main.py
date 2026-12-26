"""I Live on Priya's Desk Now.

A make.fun bounty entry: writes one short text message (1-160 characters)
to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.

Rebuild gate, from the 26 Dec winner study (bedah pemenang): the scene
has already happened before the text arrives -- Priya found the cup
empty at 2:58 and refilled it -- so the punchline is not a threat about
the future but a relationship that has already changed. The cup has a
new home on her desk, and the original owner is demoted to a visitor.
That is deliberately not the old boss-cc threat ("refill me or this
text returns with your boss copied in"): no deadline, no blackmail,
just a small, irreversible change of allegiance told after the fact.
"""

import os

# Title: I Live on Priya's Desk Now (104/160 characters).
TEXT = (
    "3:00 PM: Priya found me empty at 2:58 and refilled me. "
    "I live on her desk now, and you're just visiting."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
