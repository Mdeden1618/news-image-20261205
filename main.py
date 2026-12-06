#!/usr/bin/env python3
"""Sum up 5 December's world news in one image.

Entry for the make.fun bounty "Sum up world news in one image"
(news-image-20261205).

The program is deterministic and offline: it copies the bundled
image.png (1024x1024, pre-built) to entry.png in the output folder
using only the Python standard library. No network access, no
randomness, no timestamps, so running it twice writes exactly the
same bytes. This matters because the grader runs Python with the
standard library only -- no third-party packages are installed.

Before copying, the bundled file is validated: it must be non-empty,
its first bytes must match the JPEG or PNG signature, it must fit the
1 MiB size limit, and its dimensions (parsed from the image header)
must fit the 1024x1024 limit. After writing, the copy is read back
and compared byte for byte with the source, so a truncated or
corrupted write fails loudly instead of silently producing a bad
entry.
"""

from pathlib import Path
import hashlib
import os
import sys

HERE = Path(__file__).resolve().parent
BUNDLED = HERE / "image.png"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUT_PATH = OUT_DIR / "entry.png"

JPEG_MAGIC = bytes([0xFF, 0xD8, 0xFF])
PNG_MAGIC = bytes([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A])
MAX_BYTES = 1_048_576  # competition limit: image at most 1 MiB
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def fail(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def png_dimensions(data):
    if len(data) < 24:
        fail("PNG header too short to read dimensions")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width, height


def jpeg_dimensions(data):
    """Walk the JPEG marker stream until a Start Of Frame segment."""
    pos = 2
    while pos + 9 <= len(data):
        if data[pos] != 0xFF:
            fail("unexpected byte in JPEG marker stream")
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height = int.from_bytes(data[pos + 5:pos + 7], "big")
            width = int.from_bytes(data[pos + 7:pos + 9], "big")
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        size = int.from_bytes(data[pos + 2:pos + 4], "big")
        if size < 2:
            fail("bad JPEG segment size %d at offset %d" % (size, pos))
        pos += 2 + size
    fail("no Start Of Frame segment found in JPEG")


def read_bundled():
    """Load the bundled image and confirm it is a real JPEG or PNG."""
    try:
        data = BUNDLED.read_bytes()
    except OSError as exc:
        fail("cannot read bundled image %s: %s" % (BUNDLED, exc))
    if not data:
        fail("bundled image is empty")
    if len(data) > MAX_BYTES:
        fail("bundled image is %d bytes, over the 1 MiB limit" % len(data))
    if data.startswith(JPEG_MAGIC):
        kind = "JPEG"
    elif data.startswith(PNG_MAGIC):
        kind = "PNG"
    else:
        fail("bundled image is neither a JPEG nor a PNG")
    return data, kind


def check_dimensions(data, kind):
    """Require the image to fit the 1024x1024 competition limit."""
    if kind == "PNG":
        width, height = png_dimensions(data)
    else:
        width, height = jpeg_dimensions(data)
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        fail("image is %dx%d, over the 1024x1024 limit" % (width, height))
    return width, height


def write_output(data):
    """Write the bytes to entry.png in the output folder."""
    try:
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        OUT_PATH.write_bytes(data)
    except OSError as exc:
        fail("cannot write %s: %s" % (OUT_PATH, exc))


def verify_output(data):
    """Read the copy back and require it to match the source exactly."""
    try:
        back = OUT_PATH.read_bytes()
    except OSError as exc:
        fail("cannot read back %s: %s" % (OUT_PATH, exc))
    if len(back) != len(data):
        fail("copy at %s is %d bytes, expected %d"
             % (OUT_PATH, len(back), len(data)))
    if back != data:
        fail("copy at %s differs from the bundled image" % OUT_PATH)


def main():
    data, kind = read_bundled()
    width, height = check_dimensions(data, kind)
    write_output(data)
    verify_output(data)
    digest = hashlib.sha256(data).hexdigest()
    print("wrote %s (%s %dx%d, %d bytes, sha256 %s)"
          % (OUT_PATH, kind, width, height, len(data), digest))


if __name__ == "__main__":
    main()
