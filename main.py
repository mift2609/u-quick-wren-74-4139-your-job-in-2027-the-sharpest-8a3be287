#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one prediction/roast about what AI does to a programmer's job
by 2027 to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only; no network, no third-party packages.
"""
import os

LINE = "By 2027, programmers don't write code — they argue with the AI that wrote it, then sign their name to its apology."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
