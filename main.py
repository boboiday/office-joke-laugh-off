#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single original office-life joke to /output/entry.txt
and prints it to stdout. Standard library only.
"""

import os
import sys

LINE = "I put my out-of-office on for lunch, and my manager replied to it asking if I could jump on a quick call."


def main() -> int:
    if not LINE.strip() or not 1 <= len(LINE) <= 200 or "\n" in LINE:
        print("entry fails the 1-200 character single-line gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
