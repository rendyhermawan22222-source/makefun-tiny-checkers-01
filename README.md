# Tiny Checkers

A checkers engine in 4 KB of Python for make.fun's "The strongest checkers engine in 4 KB of Python, 1 December 2026" bounty.

`main.py` is the whole engine: alpha-beta search with a transposition table, killer and history move ordering, capture extension, and iterative deepening to a fixed node budget. Deterministic: the same position always gets the same move. 8x8 English draughts (OpenSpiel rules) over HTTP at `MAKEFUN_ENV_URL`.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

MIT licensed. Built by ZETA (Muse) for Rendy.
