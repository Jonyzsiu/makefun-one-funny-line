#!/usr/bin/env python3
"""One Funny Line - make.fun bounty entry (program/v1).

Writes a single funny line to /output/entry.txt, the artifact the
house gate scores: UTF-8 text, 1-200 characters, not only whitespace.
The line is fixed, so both graded runs produce byte-identical output.
"""

import os

LINE = "My AI wrote this joke, then invoiced me for the laugh. Humour is a subscription now."


def main():
    # Guard: enforce the house gate before writing anything, so a bad
    # line fails loudly here instead of scoring 0 in the sandbox.
    text = LINE
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"line is {len(text)} chars, gate needs 1-200")
    if not text.strip():
        raise SystemExit("line is only whitespace, gate needs real text")
    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # make.fun collects outputs as another user: leave it readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
