#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single funny excuse for being late to work to /output/entry.txt.
The line is written exactly as-is: one line, 105 characters, UTF-8.
"""
import os

LINE = "Sorry I'm late \u2014 the lift recognised my face, decided I'd had enough, and took me back down to the lobby."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Revision: read back and verify the written line is byte-for-byte the
    # entry (guards against a partial write; the entry must be exactly 105
    # chars, one line, no trailing newline).
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match LINE"
    assert len(written) == 105 and "\n" not in written

if __name__ == "__main__":
    main()
