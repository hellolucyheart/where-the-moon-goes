#!/usr/bin/env python3
"""Write one line: the funniest excuse for being late.

The excuse avoids the obvious traffic, alarm and cat routes. A small
child asks the one question no adult can answer quickly, and pride does
the rest: nobody wants to be the grown-up who passes the question on.
The delay is not an accident that happened to the speaker; it is a
choice the speaker made, and would clearly make again.
"""

import os
import sys

# Tightened revision: the quoted dodge lands last, where the laugh is,
# and every word before it only sets the trap. One line, 132 characters.
EXCUSE = (
    "Sorry I'm late — my neighbor's kid asked where the moon goes in "
    "the daytime, and I refused to be the adult who said, "
    '"Ask your dad."'
)


def output_path():
    """Return where the entry text belongs.

    The grader reads /output/entry.txt. MAKEFUN_OUTPUT_DIR lets the
    same program be exercised locally without touching /output.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    line = EXCUSE.strip()
    if not line or "\n" in line or len(line) > 200:
        print("excuse must be one line of at most 200 characters",
              file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
