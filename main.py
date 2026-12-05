#!/usr/bin/env python3
"""The excuse you blurt out after wiping production.

Entry for make.fun u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.

The program writes exactly one line to /output/entry.txt: the excuse a
developer blurts in the first second after deleting the production
database. The line is fixed and deterministic, so every run produces
byte-identical output. Before writing, the program checks the line
against its pinned SHA-256 and byte count, and re-reads the file after
writing to confirm what landed on disk matches the same pins.

Run locally: python3 main.py /tmp/out
Run as graded: python3 main.py            (writes /output/entry.txt)

Local trial (2026-12-05): two runs wrote identical 68-byte entry.txt
files, both matching the pinned hash, so the output is deterministic.
"""

import hashlib
import os
import sys

LINE = "Good news: the replica is still up. Bad news: it replicates deletes."

EXPECTED_SHA256 = "6e8548e14a6a305f33bfb8cc85ee530f52d88107a88e30cfb50dddff37ecd01d"
EXPECTED_BYTES = 68
MAX_CHARS = 140


def build_entry_bytes():
    """Encode the line and verify it against the pinned hash and size."""
    data = LINE.encode("utf-8")
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars, must be 1-{MAX_CHARS}")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    if len(data) != EXPECTED_BYTES:
        raise ValueError(f"line is {len(data)} bytes, expected {EXPECTED_BYTES}")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"line hash {digest} != pinned {EXPECTED_SHA256}")
    return data


def main(argv):
    out_dir = argv[1] if len(argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    data = build_entry_bytes()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise ValueError("entry.txt on disk does not match the pinned line")
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        raise ValueError("entry.txt hash on disk does not match the pin")
    print(f"wrote {path}: {len(written)} bytes, sha256 {EXPECTED_SHA256[:12]}...")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
