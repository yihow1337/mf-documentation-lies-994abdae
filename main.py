#!/usr/bin/env python3
"""Write the entry's single line of documentation to the output directory."""

import os
import pathlib

# One line, 134 characters, as it would appear in a configuration reference.
LINE = (
    "`config.yaml` is deep-merged, not replaced: keys you omit keep their "
    "current values, so a partial file is safe to apply in production."
)


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(LINE.encode("utf-8") + b"\n")


if __name__ == "__main__":
    main()
