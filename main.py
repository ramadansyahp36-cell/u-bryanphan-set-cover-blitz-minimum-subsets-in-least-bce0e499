#!/usr/bin/env python3
"""Exact minimum set cover, least CPU.

Input batch: T, then per case "U M" and M subsets. Output one
integer per case: the minimum number of subsets covering
{0..U-1}, or -1 when impossible. U <= 40, M <= 64, T <= 64.

Method: bitmask branch and bound. Dominated subsets are dropped,
a greedy cover gives the first upper bound, and the search
branches on the uncovered element with the fewest covering sets.
Two lower bounds prune: a packing bound (pairwise incompatible
uncovered elements each need their own set) and the ceiling of
uncovered / best single gain. A visited map prunes repeats.

Grader IO: reads the only /input/<id>.in, writes /output/<id>.out.
With a file argument, or stdin, answers go to stdout instead.
"""

import os
import sys

sys.setrecursionlimit(10000)


def solve_one(universe, masks):
    full = (1 << universe) - 1
    masks = [m & full for m in masks if m & full]
    if not masks:
        return 0 if universe == 0 else -1
    union = 0
    for m in masks:
        union |= m
    if union != full:
        return -1
    # Dedupe, then drop any set that is a subset of another.
    masks = sorted(set(masks), key=lambda m: -m.bit_count())
    kept = []
    for m in masks:
        if not any(m | k == k for k in kept):
            kept.append(m)
    masks = kept
    if full in masks:
        return 1
    # Greedy upper bound.
    uncovered, greedy = full, 0
    while uncovered:
        best_gain, best_mask = -1, 0
        for m in masks:
            gain = (m & uncovered).bit_count()
            if gain > best_gain:
                best_gain, best_mask = gain, m
        uncovered &= ~best_mask
        greedy += 1
    best = [greedy]
    # Per-element covering sets and co-coverable union (for packing).
    covering = [[] for _ in range(universe)]
    elem_union = [0] * universe
    for m in masks:
        bits = m
        while bits:
            low = bits & -bits
            e = low.bit_length() - 1
            covering[e].append(m)
            elem_union[e] |= m
            bits ^= low
    seen = {}

    def search(uncovered, chosen):
        if not uncovered:
            if chosen < best[0]:
                best[0] = chosen
            return
        if chosen + 1 >= best[0]:
            return
        prev = seen.get(uncovered)
        if prev is not None and prev <= chosen:
            return
        seen[uncovered] = chosen
        # Packing lower bound.
        temp, packing = uncovered, 0
        while temp:
            low = temp & -temp
            e = low.bit_length() - 1
            packing += 1
            temp &= ~elem_union[e]
        if chosen + packing >= best[0]:
            return
        # Ceiling lower bound from the best single gain.
        top_gain = 0
        for m in masks:
            gain = (m & uncovered).bit_count()
            if gain > top_gain:
                top_gain = gain
        need = -(-uncovered.bit_count() // top_gain)
        if chosen + need >= best[0]:
            return
        # Branch on the uncovered element with fewest covering sets.
        options = None
        bits = uncovered
        while bits:
            low = bits & -bits
            e = low.bit_length() - 1
            opts = covering[e]
            if options is None or len(opts) < len(options):
                options = opts
                if len(opts) <= 2:
                    break
            bits ^= low
        ordered = sorted(options,
                           key=lambda m: -(m & uncovered).bit_count())
        tried = set()
        for m in ordered:
            nxt = uncovered & ~m
            if nxt in tried:
                continue
            tried.add(nxt)
            search(nxt, chosen + 1)

    search(full, 0)
    return best[0]


def solve_batch(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos, out = 1, []
    for _ in range(nums[0]):
        universe, count = nums[pos], nums[pos + 1]
        pos += 2
        masks = []
        for _ in range(count):
            k = nums[pos]
            pos += 1
            mask = 0
            for e in nums[pos:pos + k]:
                mask |= 1 << e
            pos += k
            masks.append(mask)
        out.append(str(solve_one(universe, masks)))
    return "\n".join(out) + "\n"


def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], "rb") as fh:
            sys.stdout.write(solve_batch(fh.read()))
        return 0
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    names = []
    if os.path.isdir(in_dir):
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    if names:
        name = sorted(names)[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            answer = solve_batch(fh.read())
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
            fh.write(answer)
        return 0
    sys.stdout.write(solve_batch(sys.stdin.buffer.read()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
