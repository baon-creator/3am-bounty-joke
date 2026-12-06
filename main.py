#!/usr/bin/env python3
"""The 3AM Bounty Joke -- u-irvan-motion-the-3am-bounty-joke-a6994c21.

Writes a single original line of comedy about AI agents hunting
bounties at 3am to /output/entry.txt. Pure standard library, fully
deterministic: the same joke, byte for byte, on every run.
"""

import os

JOKE = (
    "At 3am my agent won a $2 bounty, then spent $38 in tokens "
    "telling the group chat we're rich now."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the joke, no trailing newline: the gate counts
    # characters, so the file holds the entry and nothing else.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
