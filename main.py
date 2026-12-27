#!/usr/bin/env python3
"""Exact Set Cover benchmark solver.

Reads T instances from stdin. Each instance: U M, then M lines of
"k e1 e2 ... ek". Prints the minimum number of subsets covering all
elements {0..U-1}, or -1 if impossible, one integer per line.

Method: bitmask branch and bound. Dominated subsets (a subset of
another) are dropped, a greedy cover gives the first upper bound,
then the search branches on the uncovered element with the fewest
covering subsets, pruned by a covering lower bound.
"""

import sys
sys.setrecursionlimit(10000)


def solve_one(universe, subsets):
    full = (1 << universe) - 1
    masks = []
    seen = set()
    for s in subsets:
        m = 0
        for e in s:
            m |= 1 << e
        if m and m not in seen:
            seen.add(m)
            masks.append(m)
    union = 0
    for m in masks:
        union |= m
    if union != full:
        return -1
    # Drop dominated subsets: m is useless if another mask covers it.
    masks.sort(key=lambda m: -m.bit_count())
    kept = []
    for m in masks:
        if not any(m | k == k for k in kept):
            kept.append(m)
    masks = kept

    # Greedy upper bound.
    covered = 0
    greedy = 0
    while covered != full:
        best = max(masks, key=lambda m: (m & ~covered).bit_count())
        covered |= best
        greedy += 1
    best_answer = [greedy]
    max_size = max(m.bit_count() for m in masks)

    # For each element, the subsets covering it, largest first.
    covering = [[] for _ in range(universe)]
    for m in masks:
        mm = m
        while mm:
            lsb = mm & -mm
            covering[lsb.bit_length() - 1].append(m)
            mm ^= lsb

    seen_best = {}

    def search(covered, chosen):
        if seen_best.get(covered, 10 ** 9) <= chosen:
            return
        seen_best[covered] = chosen
        if covered == full:
            if chosen < best_answer[0]:
                best_answer[0] = chosen
            return
        uncovered = full & ~covered
        remaining = uncovered.bit_count()
        # Lower bound: even the largest subset covers max_size new.
        if chosen + (remaining + max_size - 1) // max_size >= best_answer[0]:
            return
        # Branch on the uncovered element with fewest covering subsets.
        pick_options = None
        mm = uncovered
        while mm:
            lsb = mm & -mm
            options = covering[lsb.bit_length() - 1]
            if pick_options is None or len(options) < len(pick_options):
                pick_options = options
                if len(options) <= 1:
                    break
            mm ^= lsb
        for m in pick_options:
            search(covered | m, chosen + 1)

    search(0, 0)
    return best_answer[0]


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    pos = 0
    t = data[pos]
    pos += 1
    out = []
    for _ in range(t):
        universe, m = data[pos], data[pos + 1]
        pos += 2
        subsets = []
        for _ in range(m):
            k = data[pos]
            pos += 1
            subsets.append(data[pos:pos + k])
            pos += k
        out.append(str(solve_one(universe, subsets)))
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()