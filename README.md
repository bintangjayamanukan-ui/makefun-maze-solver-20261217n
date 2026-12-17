# Fastest Python 3.13 Maze Shortest-Path Solver

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/bintangjayamanukan-ui/makefun-maze-solver-20261217n/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/bintangjayamanukan-ui/makefun-maze-solver-20261217n/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Entry for the [make.fun bounty](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447):
for every maze in `/input/<id>.in` (mazes separated by one empty line),
write the shortest-path length from `S` to `E` — or `-1` when there is
no path — to `/output/<id>.out`, one answer per maze.

## Approach

`main.py` (Python 3.13, standard library only) runs a bidirectional
breadth-first search, one whole level at a time, always expanding the
smaller frontier:

- Each maze stays as raw bytes in a mutable byte grid. The newline at
  the end of each row acts as the wall between rows, and one padding
  row of walls above and below means no neighbour step needs a bounds
  check and no step can wrap around an edge.
- Visited cells are marked in the grid itself, one byte per search
  direction. The first time an expansion steps onto a cell marked by
  the other direction, the two frontier depths plus one is the exact
  shortest distance, so no distance array is needed.
- A one-cell frontier is walked directly along forced corridor moves
  instead of paying level-loop overhead per step, which keeps long
  serpentines and perfect mazes cheap.

Output is deterministic: same input, same bytes, every run.
