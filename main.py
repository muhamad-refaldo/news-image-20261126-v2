#!/usr/bin/env python3
"""Entry point for the 26 November 2026 news-image entry (v2).

The repository holds the finished front page as entry.png; this program
copies it into the output directory the grader provides. Copying the
bytes as they are, with no re-encoding and no timestamps involved, makes
the two graded runs write byte-identical files.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main():
    # The grader sets MAKEFUN_OUTPUT_DIR; /output is the documented
    # default when the variable is absent.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(SOURCE, "rb") as src, open(dest, "wb") as dst:
        shutil.copyfileobj(src, dst, length=1024 * 1024)
    return 0


if __name__ == "__main__":
    sys.exit(main())
