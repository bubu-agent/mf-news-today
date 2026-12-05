#!/usr/bin/env python3
"""Deliver the committed broadsheet image to the grading output.

The entry is a finished 1024x1024 PNG checked into this repository.
This script only validates it and copies it byte-for-byte to the
output directory. Standard library only, no network, no randomness:
two runs always produce the same file.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1024 * 1024
MAX_EDGE = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

SRC_NAME = "entry.png"
DST_NAME = "entry.png"


def repo_root() -> str:
    return os.path.dirname(os.path.abspath(__file__))


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def read_png_size(path: str) -> tuple[int, int]:
    """Return (width, height) from the IHDR chunk of a PNG file."""
    with open(path, "rb") as handle:
        head = handle.read(33)
    if len(head) < 33 or head[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file")
    if head[12:16] != b"IHDR":
        raise ValueError("PNG is missing its IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def validate(path: str) -> None:
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"entry.png is {size} bytes, over the 1 MiB limit")
    width, height = read_png_size(path)
    if width > MAX_EDGE or height > MAX_EDGE:
        raise ValueError(f"entry.png is {width}x{height}, over 1024x1024")


def main() -> int:
    source = os.path.join(repo_root(), SRC_NAME)
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    validate(source)
    dest = os.path.join(dest_dir, DST_NAME)
    shutil.copyfile(source, dest)
    # Re-check the delivered file so a bad copy can never pass silently.
    validate(dest)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as error:
        print(f"main.py: {error}", file=sys.stderr)
        sys.exit(1)
