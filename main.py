#!/usr/bin/env python3
"""Minimum Spanning Tree Blitz - exact MST solver (Kruskal + union-find).

Reads one undirected weighted graph and writes the total weight of its
minimum spanning tree, or -1 when the graph is not connected.

Grading contract: the graph is read from /input/<id>.in (the only file in
/input) and the answer is written to /output/<id>.out. In grading,
standard input is closed, so a read from stdin returns nothing and the
program falls through to the /input file. When stdin does carry data
(local testing), the graph is read from stdin and the answer is written
to stdout instead; stdin wins whenever it is non-empty, so a stray file
left in /input by another task can never hijack a run.

Input format: first line n m, then m lines "u v w" (0-based vertices,
0 <= w < 2**62). Loops and repeated edges may occur. A one-vertex graph
is connected and its answer is 0. The answer may exceed 2**63, so all
arithmetic is exact Python int arithmetic - no floats anywhere.

Speed notes (caps are ~1.05-1.28 s wall per hidden test, interpreter start
included, at most 50,000 vertices / 100,000 edges):
  - parse with map(int, data.split()) and build the edge list with one
    zip over the same iterator: the parse loop runs at C speed;
  - loops (u == v) can never join the tree, so they are dropped while
    building the edge list instead of being sorted and probed;
  - edges sort as (weight, u, v) tuples with the C-level Timsort;
  - union-find uses union by size with path halving, and both finds are
    inlined in the scan loop so there is no per-edge function call;
  - the scan stops as soon as n - 1 tree edges are taken.

Standard library only.
"""

import os
import sys


def solve(data):
    """Return the MST total weight for the graph in `data` (bytes), or -1."""
    it = iter(map(int, data.split()))
    try:
        n = next(it)
    except StopIteration:
        return -1
    next(it)  # m: the edge triples that follow are consumed by zip below
    if n <= 1:
        return 0
    # (weight, u, v) triples, in file order, three numbers at a time.
    # Loops are dropped here: no spanning tree ever uses one.
    edges = [(w, u, v) for u, v, w in zip(it, it, it) if u != v]
    if len(edges) < n - 1:
        return -1
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # find(u) with path halving, inlined
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        # find(v) with path halving, inlined
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if u != v:
            if size[u] < size[v]:
                u, v = v, u
            parent[v] = u
            size[u] += size[v]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    # Standard input wins when it carries data (local testing). In
    # grading stdin is closed, so this read returns b'' (or raises) and
    # we fall through to the /input file.
    try:
        data = sys.stdin.buffer.read()
    except Exception:
        data = b""
    if data:
        sys.stdout.write(str(solve(data)) + "\n")
        return

    in_dir = "/input"
    out_dir = "/output"
    names = []
    if os.path.isdir(in_dir):
        names = [nm for nm in os.listdir(in_dir) if nm.endswith(".in")]
        if not names:
            names = os.listdir(in_dir)
    if not names:
        return
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs(out_dir, exist_ok=True)
    ans = solve(data)
    with open(os.path.join(out_dir, stem + ".out"), "wb") as f:
        f.write(str(ans).encode("ascii"))
        f.write(b"\n")


if __name__ == "__main__":
    main()
