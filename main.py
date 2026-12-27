#!/usr/bin/env python3
"""One Image: The Penguin on the Night Shift at the Tiny Lighthouse.

Writes exactly one image to /output/entry.png: a plump penguin in a
striped nightcap and red scarf, balanced on tiptoe on a stack of three
thick books so it can reach the brass crank of a tiny red-and-white
lighthouse barely taller than itself, one flipper turning the crank,
the other clutching a steaming mug of cocoa, eyelids heavy. The lamp
casts one warm golden beam across the night sea to two sleepy
sailboats whose sails droop like closed eyelids. No text, no caption.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT = "/output/entry.png"

# Competition gate: /output/entry.png must be a whole PNG or JPEG, at
# most 1 MiB and at most 1024x1024. Verify before copying so a bad
# asset fails loudly here instead of scoring Valid = 0.
MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_gate(path: str) -> tuple[int, int, int]:
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB gate")
    with open(path, "rb") as fh:
        header = fh.read(24)
    if header[:8] != PNG_SIGNATURE or header[12:16] != b"IHDR":
        raise SystemExit("entry.png is not a whole PNG (bad signature/IHDR)")
    width, height = struct.unpack(">II", header[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit(f"entry.png is {width}x{height}, over 1024x1024")
    return width, height, size


def main() -> None:
    width, height, size = check_gate(SOURCE)
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"wrote {OUTPUT}: {width}x{height} PNG, {size} bytes")


if __name__ == "__main__":
    main()
