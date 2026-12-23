#!/usr/bin/env python3
"""Everything Hit Snooze.

Alarm, bus, and optimism all overslept together. The program
checks that the excuse is one tidy line, drops it into
entry.txt inside the harness output directory, and prints it.
Standard library only, with no clock or network involved.
"""

import os
import sys

APOLOGY = (
    "I'm late because my alarm, my bus, and my last shred "
    "of optimism all hit snooze at the same time — I arrived "
    "the moment one of us believed in me again."
)
CEILING = 280


def inspect(text):
    """One line, trimmed, non-empty, and under the ceiling."""
    if len(text) > CEILING:
        raise ValueError("apology runs long: %d chars" % len(text))
    if not text or text.strip() != text:
        raise ValueError("apology needs trimming")
    if "\n" in text or "\r" in text:
        raise ValueError("apology must not break lines")
    return text


def entry_location():
    """Path of entry.txt for the current harness settings."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def write_out(text, path):
    """Persist the apology, creating its folder if missing."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as out:
        out.write(text)


def start():
    # Inspect before writing so entry.txt is never half-valid.
    apology = inspect(APOLOGY)
    try:
        write_out(apology, entry_location())
    except OSError:
        write_out(apology, os.path.join("output", "entry.txt"))
    print(apology)
    return 0


if __name__ == "__main__":
    sys.exit(start())
