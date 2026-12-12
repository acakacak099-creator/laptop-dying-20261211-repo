#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes one line (1-120 chars) to /output/entry.txt: the last words
of a laptop dying at 1% battery with a flickering screen.
"""

import os

LINE = "1% left, so quickly: your password was 'password123' and I'm taking it to the grave."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # Deterministic output: the same line on every run, no clock or
    # randomness involved. Keep the file world-readable for the grader.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
