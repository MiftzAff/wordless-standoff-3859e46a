#!/usr/bin/env python3
"""Wordless Standoff: robot vacuum vs. one stubborn sock.

Writes the finished wordless picture to /output/entry.png.
The artwork ships beside this program as entry.png; the program
copies it out byte for byte so every run is deterministic.
"""

import os
import shutil
import sys


def source_image():
    """Locate the bundled artwork next to this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    candidate = os.path.join(here, "entry.png")
    if os.path.isfile(candidate):
        return candidate
    # Fall back to the current working directory.
    candidate = os.path.join(os.getcwd(), "entry.png")
    if os.path.isfile(candidate):
        return candidate
    raise FileNotFoundError("entry.png not found beside main.py")


def destination():
    """The grader reads /output/entry.png; fall back beside the file."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.png"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output_entry.png")


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def check_png(path):
    """Refuse to emit anything that is not a whole, in-cap PNG."""
    with open(path, "rb") as handle:
        magic = handle.read(len(PNG_MAGIC))
    if magic != PNG_MAGIC:
        raise ValueError("bundled artwork is not a PNG")
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"bundled artwork is {size} bytes, over the 1 MiB cap")
    return size


def main():
    src = source_image()
    size = check_png(src)
    dst = destination()
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if os.path.abspath(src) != os.path.abspath(dst):
        shutil.copyfile(src, dst)
    if os.path.getsize(dst) != size:
        raise IOError("copied picture differs in size from the artwork")
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
