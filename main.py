#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "The Worst Git Commit Message One-Liner"
($$2, https://make.fun/bounty/u-hamsyh-the-worst-git-commit-message-one-liner-57e15d6a),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: a single-line git commit message and the worst plausible one: it reads as something a team would really paste into a commit, hides what actually changed behind a revert-of-a-revert, and is the kind of line a developer quotes in chat the next morning.
"""

import os
from pathlib import Path

LINE = (
    'Reverted the revert of the fix that broke prod on Friday'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
