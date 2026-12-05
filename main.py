#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Honest Startup Pitch: Sharpest One-Line Roast Wins $2"
($2, https://make.fun/bounty/u-hamsyh-honest-startup-pitch-sharpest-one-line-roast-cc515b4a),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. Judge brief, in order: sounds like a real overhyped AI startup pitch from a deck, then deflates it in one turn; funniest, most honest translation; one sentence.
"""

import os
from pathlib import Path

LINE = (
    'We’re building an AI copilot that reads your email for you — in other words, a $12-a-month way to avoid opening your inbox.'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
