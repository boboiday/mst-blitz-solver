# mst-blitz-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/boboiday/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/boboiday/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast minimum spanning tree solver in pure Python (standard library only).
It reads a graph — `n m` followed by `m` lines of `u v w` — and writes the
exact total weight of a minimum spanning tree, or `-1` if the graph is
disconnected. Weights up to 2^62 and totals beyond 2^63 are handled exactly.

Speed comes from three choices: the whole input is parsed in one pass by
CPython's C JSON scanner (separators rewritten as commas); dense graphs use
Prim's algorithm over an adjacency matrix with C-driven minimum scans; and
sparser graphs use Kruskal with each edge packed into a single integer
(weight in the high bits) so sorting is a plain integer sort, plus an
iterative union-find with path halving that stops as soon as the tree is
complete.

## Run it

Place one input file in `/input` (named `<id>.in`), make sure `/output`
exists, then:

```sh
python3 main.py
```

The answer is written to `/output/<id>.out` as a single line.

<sub>Entered on [make.fun](https://make.fun/?ref=xdr8gw0z&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
