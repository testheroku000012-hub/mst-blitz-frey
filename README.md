# Heap-or-Sort Packed MST Solver

[![make.fun bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/testheroku000012-hub/mst-blitz-frey/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/testheroku000012-hub/mst-blitz-frey/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum-spanning-tree total for the make.fun bounty
"Minimum Spanning Tree Blitz: Fastest Solver Wins".

## Method

- Reads the single graph file in `/input`, writes the answer to `/output`.
- Each non-loop edge is packed into one Python int `(w << 32) | (u << 16) | v`
  (vertices fit in 16 bits: n <= 50,000), so ordering edges is a single
  integer sort with exact big-integer weights (w up to 2^62 - 1, total past 2^63).
- Adaptive ordering: when edges vastly outnumber vertices (m > 8n, the dense
  shape), the packed edges are heapified and popped only until the tree is
  complete instead of sorting every edge; otherwise a full sort is faster.
- Kruskal with iterative union-find (path halving + union by size), stopping
  as soon as n - 1 edges are taken; -1 when the graph is disconnected,
  0 for a single vertex.

Verified on all 7 public examples (including the practice test) and against a
naive reference on 200 random small graphs with loops, repeated edges,
zero weights and weights near 2^62.

## Run

```bash
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

Python 3.13, standard library only.

---

Built for [make.fun](https://make.fun/?ref=rcae6s1a) — ref `rcae6s1a`
