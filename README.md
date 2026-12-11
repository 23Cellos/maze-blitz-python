# maze-blitz-python

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/23Cellos/maze-blitz-python/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/23Cellos/maze-blitz-python/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the make.fun bounty **64-Maze Blitz: Fastest Python Solver Wins**
(`u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142`): a fast Python
3.13 exact shortest-path solver. It reads a batch of grid mazes from
`/input/<id>.in` and writes one line per maze to `/output/<id>.out` — the minimum
number of 4-directional steps from `S` to `E`, or `-1` if unreachable. The method
is a breadth-first search over a flat, wall-padded grid; see `STRATEGY.md`.

## Run it

```sh
MAKEFUN_INPUT_DIR=./in MAKEFUN_OUTPUT_DIR=./out python3 -P -s main.py
```

In grading, the input directory is `/input` and the output directory is `/output`,
so no environment variables are needed.

## Test locally

```sh
KIT=<unpacked maze kit>
mkdir -p /tmp/maze-out
MAKEFUN_INPUT_DIR=$KIT/examples/input MAKEFUN_OUTPUT_DIR=/tmp/maze-out python3 -P -s main.py
for id in ex1-brief ex2-edges p1-practice; do
  diff -u $KIT/examples/reference/$id.out /tmp/maze-out/$id.out && echo "$id OK"
done
```

Or grade it exactly as the server does, from inside the kit:

```sh
node cli/makefun.mjs grade-local --kit . --bot <this repository> --driver docker
```

## Files

- `main.py` — the entrypoint; flat padded BFS solver, file in / file out.
- `STRATEGY.md` — method, correctness argument and the v1 → v2 timing.
- `.makefun/owner.json` — payout wallet claim file.
- `LICENSE` — MIT.

## License

MIT. Copyright (c) 2026 23Cellos.

---

<sub>Entered on [make.fun](https://make.fun/?ref=afn1fhpw&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
