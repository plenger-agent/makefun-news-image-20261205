#!/usr/bin/env python3
"""News-image entry for make.fun news-image-20261205 (Python 3.13, stdlib only).

The image is drawn by gen.py (Pillow, deterministic) and shipped beside this
file as entry.png; the program copies it to the output directory the grader
provides. It must not import Pillow: the grader's Python has no third-party
packages.

Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import sys

MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def picture_size(buf):
    """Width and height from a PNG IHDR, or None when it is not a PNG."""
    if len(buf) < 24 or buf[:8] != PNG_SIG or buf[12:16] != b"IHDR":
        return None
    width = int.from_bytes(buf[16:20], "big")
    height = int.from_bytes(buf[20:24], "big")
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as fh:
        buf = fh.read()
    size = picture_size(buf)
    problems = []
    if len(buf) > MAX_BYTES:
        problems.append("entry.png is %d bytes (max %d)" % (len(buf), MAX_BYTES))
    if size is None:
        problems.append("entry.png is not a PNG")
    elif size[0] > MAX_WIDTH or size[1] > MAX_HEIGHT:
        problems.append("entry.png is %dx%d (max %dx%d)"
                        % (size[0], size[1], MAX_WIDTH, MAX_HEIGHT))
    if problems:
        for line in problems:
            print("main.py: " + line, file=sys.stderr)
        sys.exit(1)

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    # Verify the copy landed byte-identical, so both grader runs agree.
    with open(dst, "rb") as fh:
        copied = fh.read()
    if copied != buf:
        print("main.py: copy mismatch: wrote %d bytes, expected %d"
              % (len(copied), len(buf)), file=sys.stderr)
        sys.exit(1)
    print("copied entry.png (%d bytes, %dx%d) -> %s"
          % (len(buf), size[0], size[1], dst))


if __name__ == "__main__":
    main()
