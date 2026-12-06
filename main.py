"""One Line, One Excuse — entry program.

The grader runs this file with Python 3 (standard library only, no
network). It writes exactly one text to /output/entry.txt: UTF-8,
1 to 200 characters, a single line, a single sentence giving a funny
excuse for a game studio delaying its biggest game yet again.

The excuse itself lives here as EXCUSE, so the run is deterministic:
the same program always writes the same line.
"""

import hashlib
import os
import sys

EXCUSE = (
    "Our lead designer accidentally shipped the delay announcement "
    "as a playable level, and playtesters rated it the best part "
    "of the game."
)

OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.txt")
MIN_CHARS = 1
MAX_CHARS = 200


def main():
    line = EXCUSE.strip()
    if len(line) < MIN_CHARS or len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, outside the 1-200 limit" % len(line)
        )
    if not line:
        raise ValueError("entry is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # The brief asks for one sentence, so exactly one terminal mark,
    # sitting at the very end of the line.
    terminators = sum(line.count(c) for c in ".!?")
    if terminators != 1 or line[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")
    # The brief asks for an excuse about a delayed game: the line
    # must say so, or it is off-brief.
    lowered = line.lower()
    if "delay" not in lowered:
        raise ValueError("entry must mention the delay")
    if "game" not in lowered:
        raise ValueError("entry must mention the game")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    with open(OUTPUT, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("written output does not match the excuse")
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    print("wrote %s: %d characters, sha256 %s" % (OUTPUT, len(line), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
