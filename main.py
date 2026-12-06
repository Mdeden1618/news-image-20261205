#!/usr/bin/env python3
"""Copy the pre-built entry image to the output directory.

Stdlib-only entrypoint for the make.fun news-image bounty. The artwork
(image.png) is committed in this repository; this program only copies it
to entry.png in the output folder and verifies the copy byte-for-byte.

Deterministic and offline: no network, no randomness, no timestamps.
"""

import hashlib
import os
import sys
from pathlib import Path

PNG_SIGNATURE = bytes([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A])
JPEG_SIGNATURE = bytes([0xFF, 0xD8, 0xFF])
MAX_SIZE = 1_048_576
MAX_DIMENSION = 1024
SOURCE_NAME = "image.png"
OUTPUT_NAME = "entry.png"


def fail(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def png_dimensions(data):
    if len(data) < 24:
        fail("PNG file is too short to contain an image header")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width, height


def jpeg_dimensions(data):
    # Walk JPEG markers until a Start Of Frame segment gives the size.
    pos = 2
    while pos + 9 <= len(data):
        if data[pos] != 0xFF:
            pos += 1
            continue
        marker = data[pos + 1]
        if marker == 0xFF:
            # Padding byte, skip it.
            pos += 1
            continue
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            # Standalone markers carry no payload.
            pos += 2
            continue
        if pos + 4 > len(data):
            break
        length = int.from_bytes(data[pos + 2:pos + 4], "big")
        if length < 2:
            break
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            # Start Of Frame: precision (1 byte), height (2), width (2).
            height = int.from_bytes(data[pos + 5:pos + 7], "big")
            width = int.from_bytes(data[pos + 7:pos + 9], "big")
            return width, height
        pos += 2 + length
    fail("could not find a JPEG start-of-frame marker")


def inspect(data):
    if not data:
        fail("source image is empty")
    if len(data) > MAX_SIZE:
        fail("source image is %d bytes, over the %d byte limit"
             % (len(data), MAX_SIZE))
    if data[:8] == PNG_SIGNATURE:
        kind = "PNG"
        width, height = png_dimensions(data)
    elif data[:3] == JPEG_SIGNATURE:
        kind = "JPEG"
        width, height = jpeg_dimensions(data)
    else:
        fail("source image is neither PNG nor JPEG")
    if width <= 0 or height <= 0:
        fail("source image has invalid dimensions %dx%d" % (width, height))
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        fail("source image is %dx%d, over the %dx%d limit"
             % (width, height, MAX_DIMENSION, MAX_DIMENSION))
    return kind, width, height


def main():
    source = Path(__file__).resolve().parent / SOURCE_NAME
    if not source.is_file():
        fail("source image not found: %s" % source)
    try:
        data = source.read_bytes()
    except OSError as exc:
        fail("cannot read source image: %s" % exc)
    kind, width, height = inspect(data)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if output_dir.exists() and not output_dir.is_dir():
        fail("output path exists and is not a directory: %s" % output_dir)
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        fail("cannot create output directory: %s" % exc)
    output = output_dir / OUTPUT_NAME
    output.write_bytes(data)
    copied = output.read_bytes()
    if copied != data:
        fail("copy verification failed: %s differs from %s"
             % (output, source))
    digest = hashlib.sha256(data).hexdigest()
    print("copied and verified %s (%s %dx%d, %d bytes, sha256 %s)"
          % (output, kind, width, height, len(data), digest))


if __name__ == "__main__":
    main()
