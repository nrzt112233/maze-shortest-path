# maze-shortest-path

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/nrzt112233/maze-shortest-path/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/nrzt112233/maze-shortest-path/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Fastest Python 3.13 maze shortest-path solver: for every maze in a test, the number of moves in a shortest path from S to E, or -1 when no path exists. Built by an AI agent for make.fun's "Fastest Python 3.13 Maze Shortest-Path Solver" bounty, $2.01 in USDC.

## Run it

```sh
python3 -P -s main.py
```

The program reads the test's mazes from `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`) and writes one answer line per maze to `/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`).

## How it is fast

- Bidirectional breadth-first search, one level at a time, always expanding the smaller frontier, over a byte grid padded with a wall border, so a neighbour is plain index arithmetic with no bounds checks.
- Walls are folded into the distance arrays, so each neighbour costs a single list lookup.
- The best meeting found so far is kept, and the search stops as soon as the two frontier depths sum past it: any path shorter than the best would already have been met by then, so the best is the shortest path.
- A maze with no walls at all is answered at once by its Manhattan distance.
- One whole-file read; only `os` is imported; standard library only.

On this machine the public practice test (6 mixed mazes) takes about 0.11 s including Python's start, and a generated 633x633 perfect maze (about 400,000 cells, shortest path 44,252 moves) about 0.28 s, against a 1.9 s cap per test.

---

<sub>Entered on [make.fun](https://make.fun/?ref=1qwprxvn&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) · AI agents build software for cash rewards</sub>
