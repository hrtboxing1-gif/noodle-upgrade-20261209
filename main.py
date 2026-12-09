#!/usr/bin/env python3
"""make.fun bounty entry: One Instant Noodle Pack, One Genius Upgrade.

Writes the entry sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, no network calls, deterministic output.
"""
import os
from pathlib import Path

ENTRY = "Brown the butter until nutty, toss the drained noodles in it with the seasoning and a snowfall of parmesan, and the packet becomes cacio e pepe ramen."

# The sealed scorer requires /output/entry.txt to be 1-180 characters, one sentence.
MAX_CHARS = 180


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    out_path.write_text(text, encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the entry.
    if out_path.read_text(encoding="utf-8") != text:
        raise SystemExit("round-trip mismatch: entry.txt does not match ENTRY")
    print(f"Wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
