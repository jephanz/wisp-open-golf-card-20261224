#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The Wisp Open golf card — entry program.

The scorecard image ships in this repository as ``entry.png`` next to this
file. This program copies it to ``$MAKEFUN_OUTPUT_DIR/entry.png``
(default ``/output/entry.png``), which is the artifact the grader reads.

Standard library only: no third-party imports, no network access. It works
from any current working directory and only reads from its own directory,
so a read-only checkout is fine.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    destination = os.path.join(output_dir, "entry.png")

    # Fail loudly and early if the bundled card is missing or not a PNG,
    # instead of leaving a broken artifact in the output directory.
    try:
        with open(source, "rb") as handle:
            signature = handle.read(8)
    except OSError as error:
        print(f"error: cannot read bundled card {source}: {error}", file=sys.stderr)
        return 1
    if signature != b"\x89PNG\r\n\x1a\n":
        print(f"error: {source} is not a PNG file", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    if os.path.abspath(destination) != os.path.abspath(source):
        shutil.copyfile(source, destination)
    os.chmod(destination, 0o644)
    print(f"wrote {destination} ({os.path.getsize(destination)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
