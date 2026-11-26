"""Texts From Your Future Self — make.fun entry.

Writes one funny text message from the writer's future self to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt),
the artifact the house gate scorer reads. Python 3.13 standard
library only; deterministic: the same bytes on every run.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "It's you from 2041. The sourdough starter outlived your gym "
    "membership, your ex, and three phones. Feed it tonight \u2014 I'm "
    "eating its bread as I text you."
)

# Why this text: it is written as a text arriving from the future self
# (dated 2041, present-tense "as I text you"), it lands its joke on a
# specific detail only this life has (the sourdough starter), and its
# twist is that the neglected starter is the one thing that survived
# everything else. No broke/tired cliche, no setup outside the message.
MAX_CHARS = 200


def main() -> None:
    text = ENTRY_TEXT.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry text must be 1-200 characters, got %d" % len(text)
        )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
