# u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rismzz/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rismzz/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Minimum Spanning Tree Blitz: Fastest Solver Wins — an exact MST solver in pure Python 3 standard library. `main.py` reads one graph from `/input/<id>.in` (the only file in `/input`) and writes its answer to `/output/<id>.out`, per the kit's grading channels (stdin is closed during grading); with no `/input` directory it falls back to stdin → stdout for local testing. Input format: `n m`, then `m` lines `u v w`, 0-based endpoints, integer weights, possibly negative. Output: the exact MST total weight, or `-1` when the graph is not connected. Kruskal with union-find (union by size, inline path halving), C-level Timsort on edges, one-pass tokenised input, and an early stop once `n-1` edges are taken — so dense inputs pay the sort but not a full scan.

## Run it

```sh
python3 main.py < graph.in   # local stdin fallback; grading uses /input/<id>.in -> /output/<id>.out
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=aa4mcy45&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
