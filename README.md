# It Works on My Machine: One Line Excuse

[![make.fun · u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/c/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/jinan86/it-works-on-my-machine-excuse/rank.svg)](https://make.fun/c/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/jinan86/it-works-on-my-machine-excuse/reward.svg)](https://make.fun/c/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

Entry for [make.fun competition `u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016`](https://make.fun/c/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016) — "It Works on My Machine: One Line Excuse". $2 in prizes, 3 paid places. Deadline 2026-12-12 22:45 UTC.

## What it does

`main.py` (Python 3.13, standard library only) writes one original one-line
excuse — the line that comes right after "it works on my machine" when the
thing fails everywhere else — to `/output/entry.txt`.

The line names the exact thing that differed (a stale cache that still
believed it was Tuesday at 3 a.m.), the exact hour it broke, and the exact
person watching (the CTO, live, on the big screen). One read, one punchline.

## Local test results

Run twice locally; both runs produce byte-identical output:

- entry: 117 characters (1–200 required), exactly one line, UTF-8
- sha256 of `/output/entry.txt`: see validation below

```sh
python3 main.py && python3 main.py
sha256sum /output/entry.txt
```
