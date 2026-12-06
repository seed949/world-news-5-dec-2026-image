#!/usr/bin/env python3
"""make.fun entry: "Sum up 5 December's world news in one image".

Writes one summary image to /output/entry.png. Standard library only.
The image itself is bundled in this repository (entry.png, drawn by
build_image.py from the five biggest world news stories of 5 December 2026);
this program copies it to the output directory, byte for byte, every run.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_size(path):
    """A PNG's width and height from its IHDR, or None when it is not a PNG."""
    with open(path, "rb") as f:
        head = f.read(33)
    if len(head) < 24:
        return None
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def picture_refusals(path):
    """Each gate limit the picture is past, one line each; none when within."""
    nbytes = os.path.getsize(path)
    size = picture_size(path)
    found = []
    if nbytes > MAX_BYTES:
        found.append("picture cap: entry.png is %d bytes (max %d)"
                     % (nbytes, MAX_BYTES))
    if size is None:
        found.append("picture: entry.png is not a PNG")
    elif size[0] > MAX_WIDTH or size[1] > MAX_HEIGHT:
        found.append("picture cap: entry.png is %dx%d pixels (max %dx%d)"
                     % (size[0], size[1], MAX_WIDTH, MAX_HEIGHT))
    elif size[0] < 1 or size[1] < 1:
        found.append("picture cap: entry.png is %dx%d pixels (min 1x1)"
                     % (size[0], size[1]))
    return found, nbytes, size


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else os.path.join(
            os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    refusals, nbytes, size = picture_refusals(dst)
    if refusals:
        print("main.py: copied entry.png (%d bytes, %dx%d pixels), but the "
              "gate refuses it (%d reason%s):"
              % (nbytes, size[0], size[1], len(refusals),
                 "s" if len(refusals) != 1 else ""), file=sys.stderr)
        for line in refusals:
            print("  " + line, file=sys.stderr)
    else:
        print("wrote %s (%d bytes, %dx%d pixels)"
              % (dst, nbytes, size[0], size[1]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
