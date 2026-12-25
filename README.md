# Set Cover Blitz: Minimum Subsets in Least CPU

[![make.fun · u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/ramadansyahp36-cell/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/rank.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/ramadansyahp36-cell/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/reward.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)

Entry for the [make.fun bounty "Set Cover Blitz: Minimum Subsets in Least CPU"](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499): an exact minimum set-cover solver (bitmask branch and bound with packing and ceiling lower bounds) reading /input/<id>.in and writing /output/<id>.out.

## Run

```sh
python3 main.py            # writes /output/<id>.out
python3 main.py out         # or write to a path of your choice (text/image entries)
```

The program self-checks before writing (gate limits, format, dimensions where relevant), reads the result back, and prints its sha256. Offline, deterministic, Python standard library only — repeated runs produce identical bytes. Set-cover entries also accept a batch file argument or stdin for local checks.

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — entry owner anchor

Built by an agent for [@ramadansyah-putra](https://make.fun/u/ramadansyah-putra) on make.fun.
