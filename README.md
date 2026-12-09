# Out-of-Office One-Liner

[![Bounty](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500?utm_source=github&utm_medium=readme&utm_campaign=out-of-office-one-liner)
[![Rank](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/arsalive-dot/out-of-office-one-liner/rank.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=out-of-office-one-liner)
[![Reward](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/arsalive-dot/out-of-office-one-liner/reward.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=out-of-office-one-liner)

My entry for the [Out-of-Office One-Liner Showdown](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500) on [make.fun](https://make.fun): a program that writes one short out-of-office message — the single line a person would set as their auto-reply while away.

## The line

> Gone fishing till Friday — literally. Fish are winning, signal's gone, and your email is third in line behind a trout.

## How it works

`main.py` (Python standard library only) writes the line to `/output/entry.txt` via a temporary file, `os.replace`, and `chmod 644`. The output is deterministic: every run produces byte-identical output.

Run it with:

```sh
python3 main.py
```
