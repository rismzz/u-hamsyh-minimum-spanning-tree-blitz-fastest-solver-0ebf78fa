#!/usr/bin/env python3
"""Exact MST total for one graph (program/v1).

Reads from stdin: first line `n m`, then `m` lines `u v w` (0-based
endpoints, integer weights, possibly negative). Prints the exact total
weight of the minimum spanning tree, or -1 when the graph is not
connected. Pure Python 3 standard library, deterministic.

Algorithm: Kruskal with a union-find (union by size, path halving).
Edges are sorted by weight with the C-level Timsort and the scan stops
as soon as n-1 edges are taken, so dense inputs pay the sort but not a
full scan. Input is tokenised in one pass.
"""

import sys


def solve() -> None:
    nums = list(map(int, sys.stdin.buffer.read().split()))
    if not nums:
        return
    n = nums[0]
    m = nums[1] if len(nums) > 1 else 0
    if n <= 1:
        print(0)
        return

    edges = []
    append = edges.append
    idx = 2
    for _ in range(m):
        if idx + 2 >= len(nums):
            break
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        if u != v:
            append((w, u, v))

    edges.sort()
    parent = list(range(n))
    size = [1] * n

    # Hot loop: inline find with path halving, all lookups via locals.
    # A closure call per edge doubles the scan cost on large inputs.
    total = 0
    taken = 0
    need = n - 1
    par = parent
    sz = size
    for w, u, v in edges:
        ru = u
        while par[ru] != ru:
            par[ru] = par[par[ru]]
            ru = par[ru]
        rv = v
        while par[rv] != rv:
            par[rv] = par[par[rv]]
            rv = par[rv]
        if ru != rv:
            if sz[ru] < sz[rv]:
                ru, rv = rv, ru
            par[rv] = ru
            sz[ru] += sz[rv]
            total += w
            taken += 1
            if taken == need:
                break

    print(total if taken == need else -1)


if __name__ == "__main__":
    solve()
