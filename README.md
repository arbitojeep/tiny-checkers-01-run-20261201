# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/arbitojeep/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/arbitojeep/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in one file of standard-library
Python, at most 4,096 bytes.

It plays the house ladder through the env at `MAKEFUN_ENV_URL`: bitboard
negamax with alpha-beta, a transposition table, capture-only quiescence and
a fixed node budget per move (never a clock, so every trial replays the
same moves). Evaluation: material (man 100, king 250) plus a rank table
for men.

Practice Elo on the kit's trial-0 practice instance: 1049 (2 wins / 17 draws / 5 losses).

Run: `python3 -P -s main.py` with `MAKEFUN_ENV_URL` set.

---

<sub>Entered on [make.fun](https://make.fun/?ref=scyzh5ae&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
