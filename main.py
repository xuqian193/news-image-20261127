#!/usr/bin/env python3
"""Sum up 27 November's world news in one image.

The entry image is entry.png beside this file. This program copies it
to $MAKEFUN_OUTPUT_DIR/entry.png (or /output/entry.png by default).

Standard library only, no network, no clock, no randomness: two runs
write byte-identical output.
"""
import os
import shutil
import sys


def main():
    """Copy the bundled entry image to the grader's output directory."""
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    sys.exit(main())
