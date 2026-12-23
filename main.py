#!/usr/bin/env python3
"""Everything Hit Snooze — one-line entry for make.fun.

Writes exactly one line (at most 280 characters) to entry.txt in
$MAKEFUN_OUTPUT_DIR (default /output) and prints it. Pure Python
standard library, deterministic, no network.
"""
import os
from pathlib import Path

LINE = "I'm late because my alarm, my bus, and my last shred of optimism all hit snooze at the same time — I got here the moment one of us believed in me again."
MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, limit {MAX_CHARS}"
    assert "\n" not in LINE and LINE == LINE.strip(), "one clean line only"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    except OSError:
        fallback = Path("./output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
