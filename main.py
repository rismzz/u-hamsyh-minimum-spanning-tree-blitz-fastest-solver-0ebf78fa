#!/usr/bin/env python3
"""Exact MST total for one graph (program/v1).

Grading channels (per the kit's competition.yaml, which overrides the
brief's listing): the program reads the graph from /input/<id>.in (the
only file in /input) and writes its answer to /output/<id>.out.
Standard input is closed and standard output is not read during
grading, so a stdin/stdout-only program scores nothing. When /input
does not exist (local testing), it falls back to stdin -> stdout.

Input: first line `n m`, then `m` lines `u v w` (0-based endpoints,
integer weights, 0 <= w < 2^62 in grading). Output: one line, the
exact total weight of the minimum spanning tree, or -1 when the graph
is not connected. A one-vertex graph is connected; its answer is 0.
The answer can exceed 2^63, so it is kept as an exact Python int.

Algorithm: Kruskal with union-find (union by size, inline path
halving). Edges are sorted by weight with the C-level Timsort and the
scan stops as soon as n-1 edges are taken. Input is tokenised in one
pass. Pure Python 3 standard library, deterministic.
"""

import os
import sys

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return None
    n = nums[0]
    m = nums[1] if len(nums) > 1 else 0
    if n <= 1:
        return "0"

    edges = []
    append = edges.append
    idx = 2
    total_nums = len(nums)
    for _ in range(m):
        if idx + 2 >= total_nums:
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

    return str(total) if taken == need else "-1"


def main():
    names = sorted(os.listdir(INPUT_DIR)) if os.path.isdir(INPUT_DIR) else []
    if names:
        in_name = names[0]
        with open(os.path.join(INPUT_DIR, in_name), "rb") as f:
            data = f.read()
        answer = solve(data)
        if answer is None:
            return
        out_name = in_name[:-3] + ".out" if in_name.endswith(".in") else in_name + ".out"
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        with open(os.path.join(OUTPUT_DIR, out_name), "w") as f:
            f.write(answer + "\n")
    else:
        answer = solve(sys.stdin.buffer.read())
        if answer is not None:
            sys.stdout.write(answer + "\n")


if __name__ == "__main__":
    main()
