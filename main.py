#!/usr/bin/env python3
"""Release Notes From Real Life — V3.

Writes one brutally honest changelog line (158 chars) to entry.txt.
Family: a "Fix:" that makes the problem worse — the auto-archive
mechanism works in reverse and gets the author evicted.
"""

import os
import stat

ENTRY = (
    "v6.1.1 \u2014 Fix: inbox auto-archives read mail. "
    "BUG-1010: archived 3,412 emails, including my landlord's. "
    "He archived me back. Eviction notice is in the archive."
)


def main() -> None:
    # Zero-defect pre-check: the gate refuses anything over 160 chars.
    text = ENTRY.strip()
    if not 1 <= len(text) <= 160:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-160")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
