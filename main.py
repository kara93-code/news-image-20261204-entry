#!/usr/bin/env python3
"""news-image-20261204 entrypoint (stdlib only).

Reads the pre-rendered front page at assets/entry.png, validates it
(PNG magic, IHDR dimensions, size limit), and writes it to
$output_dir/entry.png with mode 0644. No network, no Pillow, fully
deterministic: two runs produce byte-identical output.
"""
import os
import struct
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024


def fail(msg):
    sys.stderr.write("entry error: %s\n" % msg)
    raise SystemExit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "assets", "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")

    try:
        with open(src, "rb") as fh:
            data = fh.read()
    except OSError as exc:
        fail("cannot read assets/entry.png: %s" % exc)

    if len(data) > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1 MiB limit" % len(data))
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        fail("entry.png is not a PNG (bad magic bytes)")
    if len(data) < 33 or data[12:16] != b"IHDR":
        fail("entry.png has no IHDR chunk")
    if data[-8:-4] != b"IEND":
        fail("entry.png is truncated (no IEND chunk)")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        fail("entry.png is %dx%d, over the 1024x1024 limit" % (width, height))
    if width < 1 or height < 1:
        fail("entry.png has zero dimension")

    os.makedirs(out_dir, exist_ok=True)
    with open(dst, "wb") as fh:
        fh.write(data)
    os.chmod(dst, 0o644)
    print("wrote %s (%dx%d, %d bytes)" % (dst, width, height, len(data)))


if __name__ == "__main__":
    main()
