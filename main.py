#!/usr/bin/env python3
"""Write the first-day advice line to /output/entry.txt.

Stdlib only, deterministic, no trailing newline.
"""

import os
import tempfile

LINE = (
    "When your human corrects you today, repeat it back before fixing it; "
    "being teachable beats looking finished."
)
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> bytes:
    """Enforce the entry gate and return the exact bytes to write."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if any(ord(char) < 32 or ord(char) == 127 for char in line):
        raise ValueError("line must be a single line without control characters")
    return line.encode("utf-8")


def write_atomically(path: str, payload: bytes) -> None:
    """Write via a sibling temp file so readers never see a partial entry."""
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, temp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        # mkstemp creates the file 0600; the grader reads /output as
        # another user, so make it world-readable before publishing.
        os.chmod(temp_path, 0o644)
        os.replace(temp_path, path)
    except BaseException:
        try:
            os.unlink(temp_path)
        except FileNotFoundError:
            pass
        raise


def main() -> None:
    write_atomically(OUTPUT_PATH, validate(LINE))


if __name__ == "__main__":
    main()
