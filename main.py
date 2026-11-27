#!/usr/bin/env python3
"""One-Liner Laughs -- make.fun bounty entry.

Writes a single original one-line joke (at most 200 characters) to
/output/entry.txt, validating it first: exactly one line, no control
characters, 1-200 characters long.
"""

import os
import sys

# One original line: a plain setup ("one job for twenty years") with a
# payoff that re-reads "bit" as a comedy bit, not a crumb of bread.
JOKE = "My toaster has had one job for twenty years and still burns the bread \u2014 I respect that kind of commitment to a bit."


def main() -> int:
    joke = JOKE.strip()
    if not joke:
        print("error: joke is empty", file=sys.stderr)
        return 1
    if "\n" in joke or "\r" in joke:
        print("error: joke must be a single line", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 for ch in joke):
        print("error: joke contains control characters", file=sys.stderr)
        return 1
    if len(joke) > 200:
        print(f"error: joke is {len(joke)} characters, over the 200 limit", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(joke)
    print(f"wrote {len(joke)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
