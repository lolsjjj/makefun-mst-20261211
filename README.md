# Minimum Spanning Tree Blitz — Fastest Exact Solver


[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/lolsjjj/makefun-mst-20261211/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/lolsjjj/makefun-mst-20261211/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)


Exact MST solver for [Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) ($2 prize pool, 10 paid places).


## Task


Read one undirected weighted graph and write the total weight of its
minimum spanning tree, or `-1` when the graph is not connected.


- Input: first line `n m`, then `m` lines `u v w` (0-based vertices,
  `0 <= w < 2**62`). Loops and repeated edges may occur; a one-vertex
  graph is connected and its answer is `0`. The answer may exceed 2^63.
- Grading: the program reads the graph from `/input/<id>.in` and writes
  its answer to `/output/<id>.out` (stdin is closed, stdout is not read).
  Locally, when stdin carries data, it reads from stdin and prints the
  answer to stdout instead.


## Algorithm


Kruskal's algorithm with union-find — the exact MST, nothing approximate:


- **Fast parse:** `map(int, data.split())` with one `zip` over the same
  iterator builds the edge list at C speed.
- **Loops dropped early:** a loop (`u == v`) can never join a tree, so it
  is filtered while building the edge list instead of being sorted.
- **C-level sort:** edges sort as `(weight, u, v)` tuples with Timsort.
- **Inline union-find:** union by size with path halving, both finds
  inlined in the scan loop (no per-edge function call).
- **Early stop:** the scan stops as soon as `n - 1` tree edges are taken.
- **Exact integers only:** no floats anywhere, so weights near 2^62 and
  answers past 2^63 stay exact.


## Speed (local, Python 3.12, loaded VM)


| Test | Solve-only | Wall incl. start |
| --- | --- | --- |
| Practice (17,600 verts / 50,600 edges) | ~0.09 s | ~0.13 s |
| Random, max size (50,000 / 100,000) | ~0.23 s | ~0.31 s |
| Long chain (49,800 + 9,200 extra) | ~0.11 s | ~0.19 s |
| Star (39,600 + 18,480 extra) | ~0.09 s | ~0.15 s |
| Dense (390 verts / 77,865 edges) | ~0.11 s | ~0.20 s |
| Tiny weights 1–3 (27,720 / 87,120) | ~0.14 s | ~0.19 s |
| Disconnected (49,800 / 59,000) | ~0.11 s | ~0.15 s |


Hidden-test caps are 1.05–1.28 s wall per test. Correctness was checked
against an independent heap-Prim implementation on 300 random small graphs
plus targeted edge cases (loops, zero weights, repeated edges, weights at
2^53/2^62−1, answers past 2^63, disconnected graphs).


## Run


```sh
python3 main.py < graph.in
```
