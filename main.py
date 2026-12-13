#!/usr/bin/env python3
"""Write the competition artifact: one home recipe line, one trick.

Reads entry.txt beside this script and writes those exact bytes to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt). No clock, no
randomness, no network: every run writes byte-identical output.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_CHARS = 200


def recipe_line() -> str:
    """The entry text, trailing newline trimmed, checked against the gate."""
    with open(os.path.join(HERE, "entry.txt"), "rb") as fh:
        line = fh.read().decode("utf-8").strip()
    if not line or len(line) > MAX_CHARS:
        raise SystemExit("entry.txt must be 1-%d non-blank characters" % MAX_CHARS)
    return line


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    line = recipe_line()
    with open(out_path, "wb") as fh:
        fh.write(line.encode("utf-8"))

    sys.stderr.write("wrote %s (%d chars)\n" % (out_path, len(line)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
