# Tiny Checkers — the strongest checkers engine in 4 KB of Python

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/qx45624sa/checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/qx45624sa/checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Entry for the make.fun bounty
[“The strongest checkers engine in 4 KB of Python, 1 December 2026”](https://make.fun/bounty/tiny-checkers-01-run-20261201).

## What it does

`main.py` (4,074 bytes, Python 3.13 standard library only) is a single-file
bitboard checkers engine: alpha-beta search with a transposition table,
capture quiescence, iterative deepening on a fixed node budget, and a
material + piece-square evaluation with endgame scaling. Fully
deterministic — no clock, no unseeded randomness.

## License

MIT — see `LICENSE`.
