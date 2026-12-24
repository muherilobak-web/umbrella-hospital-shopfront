#!/usr/bin/env python3
"""The Umbrella Hospital, No. 3 - shopfront entry.

Copies the shopfront picture that ships beside this program to
/output/entry.png, where the grader looks for it.
"""

import os
import shutil
import sys

MAX_BYTES = 1024 * 1024  # the gate's 1 MiB cap
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def find_source():
    """Locate entry.png beside this file, falling back to the cwd."""
    here = os.path.dirname(os.path.abspath(__file__))
    beside = os.path.join(here, "entry.png")
    if os.path.isfile(beside):
        return beside
    in_cwd = os.path.join(os.getcwd(), "entry.png")
    if os.path.isfile(in_cwd):
        return in_cwd
    raise FileNotFoundError("entry.png not found beside main.py or in cwd")


def check_picture(path):
    """Refuse to ship anything that would fail the gate."""
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise ValueError(f"entry.png is {size} bytes, outside 1..{MAX_BYTES}")
    with open(path, "rb") as handle:
        if handle.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            raise ValueError("entry.png does not start with a PNG signature")
    return size


def main():
    source = find_source()
    size = check_picture(source)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, destination)
    os.chmod(destination, 0o644)
    written = check_picture(destination)
    print(f"wrote {destination} ({written} bytes, source {size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
