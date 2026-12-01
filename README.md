# Tiny Checkers v2 — @walta-exchange

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/walta-exchange/tiny-checkers-akun1-v2/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/walta-exchange/tiny-checkers-akun1-v2/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A stronger checkers engine in 4,096 bytes of Python for the
Tiny Checkers $250 bounty. `main.py` plays every game through the env
and picks its move with iterative-deepening alpha-beta search under a
fixed 10,000-node budget per move, a transposition table, capture
quiescence, and an evaluation with material, piece-square terms,
mobility, back-rank guard and an endgame lead term. No clock is read:
the same position always gets the same move, so replays match.

## Lifecycle

1. `POST /game {}` serves the game in play.
2. While its `status` is `your_move`, send one of its `legal_moves`
   with `POST /move {"game": n, "move": "c3d4"}`.
3. Once the game is `over`, `POST /game {}` starts the next one.
4. When `/game` answers `{"status": "done"}`, the trial is over.

## Size rule

`main.py` is the whole engine: at most 4,096 bytes as committed,
Python 3.13, standard library only. It reads no other file.
