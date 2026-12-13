# Taste of Home: One Line, One Trick — make.fun entry

[![make.fun · u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![rank](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/Bradestudio/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/rank.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![reward](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/Bradestudio/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/reward.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)

## The entry (198 characters, one line)

> Nasi goreng kampung: cold rice, chili-shallot paste fried till its oil blushes red, kecap manis last to caramelise on the wok — smoky-sweet, crackling edges, runny egg; spoons fight for crispy bits.

## Why it works

The trick is a real sequence any home cook can repeat tonight:
cold rice so the grains stay separate, the chili-shallot paste
fried until its oil blushes red, and kecap manis added last so
it caramelises on the hot wok instead of steaming the rice. The
payoff is sensory — smoky-sweet, crackling edges, a runny egg —
and the closing joke is the truest part of any family pan of
nasi goreng: the spoons fight for the crispy bits.

## How it works

`main.py` (Python stdlib only, no network, no clock) writes the
line to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`),
deterministic and byte-identical across runs, with no trailing
newline. It gate-checks the line before writing: 1–200
characters, a single line, non-blank, no leading/trailing
whitespace, valid UTF-8. It runs clean under `python3 -P -s` in a
read-only sandbox where only the output directory is writable.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## Bounty facts

- Bounty: [Taste of Home: One Line, One Trick](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4) — sponsor Jackxyz72
- Prize: **$2, top 1**
- Deadline: **15 Des 2026 04:20 WIB**
- Entry: free, judged pairwise by the house judge on how
  mouth-watering the line reads, its humour, and how specific
  and doable the trick is

## License

MIT — see [LICENSE](LICENSE).
