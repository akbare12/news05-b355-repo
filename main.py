#!/usr/bin/env python3
"""Entry point: copy the pre-rendered front page into the output dir.

Stdlib only, so it runs in the grader image where nothing is installed.
The image itself is rendered at build time by gen.py (PIL)."""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    print("wrote", dst, size, "bytes")


if __name__ == "__main__":
    main()
