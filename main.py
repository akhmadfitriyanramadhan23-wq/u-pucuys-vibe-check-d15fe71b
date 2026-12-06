#!/usr/bin/env python3
"""Vibe Check — one line naming the vibe this codebase gives off.

The codebase is the make.fun entry factory: an hourly cron that knocks on
make.fun, mints another slug-named repo, and files a one-line program with a
sealed transcript, three live badges, and a claim code — then asks the judge
if it won yet. Every noun in the line is a real artifact of this repo family.
"""

import os

LINE = (
    "Every hour my cron knocks on make.fun, mints another slug-named repo, "
    "and files a one-line main.py with a sealed transcript, three live "
    "badges, and a claim code, then asks the judge if it won yet."
)

# Gate: 1-199 Unicode code points, one sentence, no padding.
count = len([*LINE])
if not 1 <= count <= 199:
    raise SystemExit(f"line is {count} code points, must be 1-199")
if LINE != LINE.strip() or "\n" in LINE:
    raise SystemExit("line must be a single non-blank line")

os.makedirs("/output", exist_ok=True)
# Exactly the line: no trailing newline, no extra whitespace.
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
