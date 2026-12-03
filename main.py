#!/usr/bin/env python3
"""Entrypoint for make.fun bounty news-image-20261203.

Validates the front-page image this repository holds (entry.png) and
copies it to $MAKEFUN_OUTPUT_DIR (default /output/entry.png).

Standard library only: the grader image has no Pillow, so this file must
never import it. The image itself is produced by generate.py (Pillow,
run at build time) and committed to the repository.
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1024 * 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
# Pinned hash of the final entry.png built by generate.py (2 runs
# byte-identical). If the image ever changes, update this pin too.
EXPECTED_SHA256 = "ea50f22f541a0f5e043ac361bfa2452acb83531c6172aad73fb6e1707c799506"


def fail(message):
    print("main.py: FAIL: " + message, file=sys.stderr)
    return 1


def main():
    if not os.path.isfile(SRC):
        return fail("entry.png missing next to main.py")
    with open(SRC, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        return fail("entry.png is %d bytes, over the 1 MiB limit" % len(data))
    if data[:8] != PNG_MAGIC:
        return fail("entry.png is not a PNG (bad magic bytes)")
    if len(data) < 33 or data[12:16] != b"IHDR":
        return fail("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        return fail("entry.png is %dx%d, expected 1024x1024" % (width, height))
    sha = hashlib.sha256(data).hexdigest()
    if sha != EXPECTED_SHA256:
        return fail("entry.png sha256 %s does not match pinned %s"
                    % (sha, EXPECTED_SHA256))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    print("main.py: OK: entry.png %dx%d, %d bytes, sha256 %s -> %s"
          % (width, height, len(data), sha, dst))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
