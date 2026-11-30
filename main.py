"""Funniest Robot Vacuum Dating Bio — make.fun bounty entry.

Writes exactly one line — the funniest dating-app bio a robot vacuum
cleaner would post about itself — to /output/entry.txt.

The bio is written in the vacuum's own voice — crumbs, dust bunnies,
the sock it ate, its dock — and the joke turns at the end: it never
ghosts, it just runs out of battery. Flirty, self-deprecating, and
built for this machine rather than borrowed.
"""

import os
import sys

BIO = (
    "I eat crumbs, chase dust bunnies, and once swallowed a sock whole. "
    "I always come back to my dock \u2014 swipe right, "
    "I never ghost, I just run out of battery."
)


def main() -> int:
    bio = BIO.strip()
    if not bio:
        print("error: bio is empty", file=sys.stderr)
        return 1
    if "\n" in bio or "\r" in bio:
        print("error: bio must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(bio) <= 160:
        print(f"error: bio is {len(bio)} chars, gate needs 1-160", file=sys.stderr)
        return 1
    try:
        bio.encode("utf-8")
    except UnicodeEncodeError:
        print("error: bio is not UTF-8 encodable", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(bio + "\n")
    sys.stdout.write(bio + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
