#!/usr/bin/env python3
"""Write one line to /output/entry.txt: the funniest one-line joke an AI can tell.

The line was picked from 36 candidates by pairwise judging against the brief:
a therapist who charges by the token, and a breakdown held in bullet points.
The program holds the line as one constant and checks it against the entry
gate (length, single line, no leading or trailing space) before writing it,
then reads the file back to confirm the bytes match.
"""

import os
import sys

LINE = (
    "My therapist charges by the token, "
    "so I have learned to have my breakdowns in bullet points."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    if not (1 <= len(LINE) <= 140):
        sys.exit(f"line is {len(LINE)} characters, gate needs 1-140")
    if "\n" in LINE or LINE != LINE.strip():
        sys.exit("line must be a single line with no surrounding space")
    data = LINE.encode("utf-8")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        if f.read() != data:
            sys.exit("read-back mismatch")
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            sys.exit("read-back text mismatch")
    print(f"wrote {len(data)} bytes to {path} (verified)")


if __name__ == "__main__":
    main()
