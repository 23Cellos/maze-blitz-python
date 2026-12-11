# Strategy

## Method

Exact breadth-first search (fewest 4-directional steps) over a flat grid padded
with a one-cell wall border:

- Each maze is copied into a `bytearray` of width `C + 2`, surrounded by `#`.
  Neighbours are therefore just `cur - 1`, `cur + 1`, `cur - W`, `cur + W` — no
  bounds checks, no row/column tuples, no set of visited pairs.
- `visited` is a flat `bytearray`; the queue is a plain list used as a queue with
  a head index, expanded one distance level at a time.
- The search returns the moment the goal cell is generated as a neighbour, at
  `dist + 1`; if the frontier empties first, the answer is `-1`.
- Input is read as bytes and split once; rows are copied into the padded grid
  with slice assignment. Files are read from `/input/<id>.in` and answers written
  to `/output/<id>.out` (the env overrides `MAKEFUN_INPUT_DIR` /
  `MAKEFUN_OUTPUT_DIR` exist only so the same program can be tested locally).
  Each output file is chmodded `0644` so the grader can read it.

## Why this is correct

BFS layers are exact shortest-path distances on an unweighted grid. The padded
border is all walls, so no step can wrap around an edge or leave the grid.
`S` and `E` are treated as open cells; only `#` blocks. One `S` and one `E` per
maze are located by scanning each row. Unreachable goals exhaust the frontier
and answer `-1`.

## Revision history (measured locally, all three public examples in one run)

- v1: BFS with `(row, col)` tuples, a `set` of seen cells and a `deque`.
  All 3 public examples correct; 0.086 s wall locally.
- v2 (submitted): flat padded `bytearray` BFS as described above.
  All 3 public examples correct; 0.047 s wall locally — about 1.8x faster.

## Verification

- `ex1-brief`, `ex2-edges` and `p1-practice` outputs byte-identical to the kit's
  `examples/reference/*.out`.
- Hand cases: brief sample (`8`, `-1`), adjacent `SE` (`1`), and a diagonal-only
  goal (`-1`) all correct.
- `node cli/makefun.mjs grade-local` from the kit grades the entry on the public
  examples under each case's 0.75 s cap, as the server's dev grade does.
