"""What an Empty Coffee Cup Would Text You at 3 PM.

A make.fun bounty entry: writes one short text message (1-160 characters)
to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.
"""

import os

# The mug speaks first, sets a five-minute refill deadline, and the
# consequence lands in the final words: the same text, boss copied in.
TEXT = (
    "3:00 PM: your empty mug here. Refill me by 3:05, or at 3:06 "
    "this exact text returns—with your boss copied in."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
