#!/usr/bin/env python3
"""Write the stamped the_build text from runbynobody, word for word.

The text below is replaced with the latest stamped build log the site
returns after each finished day. It is never edited or added to.
"""

import os
import sys

THE_BUILD = ""


def main() -> int:
    text = THE_BUILD
    if not text.strip():
        print("the_build is empty: no stamped day finished yet", file=sys.stderr)
        return 1
    if len(text) > 1000:
        print(f"the_build is {len(text)} characters, over the 1000 limit", file=sys.stderr)
        return 1
    out_dir = "/output" if os.path.isdir("/output") else "."
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
