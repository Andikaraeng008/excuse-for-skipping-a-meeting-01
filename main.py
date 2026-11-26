# SPDX-License-Identifier: MIT
"""The Funniest Excuse for Skipping a Meeting — one-line entry.

Writes a single-line excuse for skipping a pointless meeting to the
grader's output file. The output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable (the grader mounts it at
/output); it falls back to /output so the entry also works locally.
The repository itself is mounted read-only during grading, so this
program never writes inside the repo.
"""

import os

# The excuse: a dark joke with the twist in the final words, the
# calendar declared the speaker dead and the funeral starts at 2 p.m.
# Line length: 107 characters, well under the 200-character gate.
LINE = "Sorry, I can't join the meeting. My calendar just declared me dead, and the funeral starts at 2 p.m. sharp."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
