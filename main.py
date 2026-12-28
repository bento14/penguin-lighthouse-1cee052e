#!/usr/bin/env python3
"""One Image: The Penguin on the Night Shift at the Tiny Lighthouse (v2).

Writes exactly one image to /output/entry.png: a sleepy penguin in a
striped nightcap squeezed inside the glass lamp room of a tiny stubby
red-and-white lighthouse, belly pressed to the glass, holding the
glowing bulb up in one flipper so its warm beam streams across the
night sea to two large sleepy sailboats whose sails carry closed
eyelids, the other flipper clutching a steaming mug of cocoa.
The penguin is not beside the lamp; on this shift, the penguin IS
the lamp. No text, no caption, no collage.
"""

import hashlib
import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT = "/output/entry.png"

# Competition gate: /output/entry.png must be a whole PNG or JPEG, at
# most 1 MiB and at most 1024x1024. Verify before copying so a bad
# asset fails loudly here instead of scoring Valid = 0, and verify
# the copy afterwards so a truncated write is caught too.
MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_gate(path: str) -> tuple[int, int, int]:
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, outside the gate")
    with open(path, "rb") as fh:
        header = fh.read(24)
    if header[:8] != PNG_SIGNATURE or header[12:16] != b"IHDR":
        raise SystemExit("entry.png is not a whole PNG (bad signature/IHDR)")
    width, height = struct.unpack(">II", header[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit(f"entry.png is {width}x{height}, over 1024x1024")
    return width, height, size


def sha256(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    width, height, size = check_gate(SOURCE)
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    if sha256(SOURCE) != sha256(OUTPUT):
        raise SystemExit("copied entry.png differs from the source image")
    print(f"wrote {OUTPUT}: {width}x{height} PNG, {size} bytes")


if __name__ == "__main__":
    main()
