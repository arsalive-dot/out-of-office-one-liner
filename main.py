#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes a single out-of-office auto-reply line to /output/entry.txt.
The line was chosen from ten candidates scored on concrete scene,
escalation with specifics, payoff last, a second beat, no cliche,
and length used (118 of the 120-character allowance).
"""

import os

LINE = (
    "Gone fishing till Friday \u2014 literally. Fish are winning, "
    "signal's gone, and your email is third in line behind a trout."
)


def main() -> None:
    # The gate accepts 1 to 120 characters; fail loudly instead of
    # writing an entry the scorer would refuse.
    if not 1 <= len(LINE) <= 120 or not LINE.strip():
        raise ValueError(f"entry is {len(LINE)} characters, outside 1-120")
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
