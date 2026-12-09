#!/usr/bin/env python3
"""One-line excuse an AI assistant gives for being late to work.

Writes the excuse to /output/entry.txt (the harness runs this program
and reads that file). The excuse is a fixed string: an assistant's own
voice, one line, 91 characters, inside the 1-140 gate.

The joke: the lateness is blamed on machine life, not human life — a
context window gridlocked behind an enormous email thread, the way a
commuter blames traffic.
"""

import os

EXCUSE = "Sorry I'm late \u2014 my context window got stuck in traffic behind a 40,000-token email thread."


def main() -> None:
    # Self-check against the bounty gate before writing: the entry must
    # be 1-140 UTF-8 characters and not only whitespace.
    text = EXCUSE.strip()
    if not text or not 1 <= len(text) <= 140:
        raise SystemExit("excuse fails the 1-140 character gate")
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
