"""ID 710. Enumerate ordered lists, test the interleaving obstruction and entropy."""
from collections import Counter
from itertools import product
from math import prod


def earlier(a, b):
    return sum(x < y for x, y in zip(a, b)) >= 2


def obstruction(rows, axis):
    fibers = {}
    for i, row in enumerate(rows):
        x, y, z = row[axis:] + row[:axis]
        fibers.setdefault(x, []).append((i, y, z))
    seen = {}
    for x, fiber in fibers.items():
        for i, y, _ in fiber:
            for j, _, z in fiber:
                for k, l in seen.setdefault((y, z), []):
                    assert i < k < j < l or k < i < l < j or j < l < i < k or l < j < k < i
                seen[y, z].append((i, j))
    return any(len(v) > 1 for v in seen.values())


def audit(n):
    points = list(product(range(1, n + 1), repeat=3))
    after = {a: {b for b in points if earlier(a, b)} for a in points}
    counts = Counter()
    overlaps = Counter()

    def visit(rows, pool):
        m = len(rows)
        counts[m] += 1
        assert m*m <= n**3
        if m:
            # Exponentiate m times the uniform entropy inequality.
            assert prod(d**d for axis in zip(*rows)
                        for d in Counter(axis).values()) <= m**m
            overlaps[sum(obstruction(rows, k) for k in range(3))] += 1
        for a in pool:
            visit(rows + (a,), pool & after[a])

    visit((), set(points))
    print(n, "lists by length", [counts[i] for i in range(max(counts)+1)],
          "nonempty by overlapping axes", [overlaps[i] for i in range(4)])
    return max(counts)


if __name__ == "__main__":
    assert [audit(n) for n in range(5)] == [0, 1, 2, 4, 8]
    witness = [(1, 1, 1), (2, 1, 2), (1, 2, 3), (2, 3, 3)]
    assert all(earlier(a,b) for i,a in enumerate(witness) for b in witness[i+1:])
    assert obstruction(witness, 0)
    # Disjoint consecutive blocks enforce strict increase at every boundary.
    example = []
    offset = [0, 0, 0]
    for k in range(3):
        block = [a[k:] + a[:k] for a in witness]
        example.extend(tuple(x+t for x,t in zip(a,offset)) for a in block)
        offset = [x+max(col) for x,col in zip(offset,zip(*block))]
    assert offset == [8,8,8]
    assert all(earlier(a,b) for i,a in enumerate(example) for b in example[i+1:])
    assert all(obstruction(example, k) for k in range(3))
