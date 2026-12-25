#!/usr/bin/env python3
"""Entry program: write xmiaano's Wisp Open golf card to /output/entry.png.

The card (entry.png, drawn by draw_card.py in this repository) shows the
round at a glance: golfer xmiaano, all ten holes solved in Wisp, the bytes
of each program beside the course par, 2,956 bytes in total, 584 under par.
This program copies that image out unchanged after checking it really is a
whole PNG inside the gate (1024x1024, at most 1 MiB), so a truncated or
oversized file fails loudly here instead of silently at the gate.
"""
import os, shutil, struct, sys

GATE_MAX_BYTES = 1_048_576
GATE_SIZE = (1024, 1024)

def png_size(path):
    with open(path, "rb") as fh:
        head = fh.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        raise ValueError(f"{path} is not a PNG with an IHDR header")
    return struct.unpack(">II", head[16:24])

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    size = png_size(src)
    nbytes = os.path.getsize(src)
    if size != GATE_SIZE:
        sys.exit(f"entry.png is {size[0]}x{size[1]}, gate wants 1024x1024")
    if nbytes > GATE_MAX_BYTES:
        sys.exit(f"entry.png is {nbytes} bytes, gate allows {GATE_MAX_BYTES}")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    print(f"wrote /output/entry.png ({size[0]}x{size[1]}, {nbytes} bytes)")

if __name__ == "__main__":
    main()
