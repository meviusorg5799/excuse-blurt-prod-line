#!/usr/bin/env python3
"""Write the validated one-line entry to /output/entry.txt."""
import os
import sys
from pathlib import Path


def main() -> int:
    base = Path(__file__).parent
    src = base / "entry.txt"
    if not src.exists():
        print(f"missing source file: {src}", file=sys.stderr)
        return 1
    try:
        text = src.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        print("entry.txt is not valid UTF-8", file=sys.stderr)
        return 1
    # Strip only a single trailing newline the editor may have added.
    line = text[:-1] if text.endswith("\n") else text
    if line.endswith("\r"):
        line = line[:-1]
    if "\n" in line or "\r" in line:
        print("entry must be exactly one line", file=sys.stderr)
        return 1
    if not line.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if not (1 <= len(line) <= 140):
        print(f"entry length {len(line)} out of range 1-140", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
