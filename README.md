# Tiny Checkers Engine

[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/abdurrohman69/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/abdurrohman69/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A strong English-draughts engine in under 4 KB of Python: alpha-beta search with a transposition table, quiescence through forced captures, iterative deepening to a fixed node budget, and a material + piece-square evaluation.

## Run

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

It plays every game the env serves and exits when the trial is done. No model calls, no clock in the search — every move is deterministic.

## Practice

Kit-packed build (`node cli/makefun.mjs compress golf.py --out main.py`): practice trial-0 Elo 1037, 4W/15D/5L, 0 illegal moves, replay byte-identical.
