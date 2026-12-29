"""Exact ranks of restrictions of local number-preserving words. Standard library."""
from itertools import combinations
from collections import defaultdict
from math import gcd

def choose(mask, k):
    indices = [i for i in range(mask.bit_length()) if mask >> i & 1]
    for group in combinations(indices, k):
        yield sum(1 << i for i in group)

def rank(rows):
    pivots = {}
    for row in rows:
        v = {i:z for i,z in enumerate(row) if z}
        while v:
            i = min(v)
            if i not in pivots:
                pivots[i] = v
                break
            w = pivots[i]
            a,b = v[i],w[i]
            if b != 1:
                v = {j:b*z for j,z in v.items()}
            for j,z in w.items():
                v[j] = v.get(j,0) - a*z
                if not v[j]:
                    del v[j]
            if v:
                scale = gcd(*v.values())
                if scale != 1:
                    v = {j:z//scale for j,z in v.items()}
    return len(pivots)

def words(n, intervals):
    """Words with raises A, lowers B, and occupied projectors S on disjoint sites."""
    groups = defaultdict(set)
    for w in intervals:
        for m in range(w.bit_count() // 2 + 1):
            for A in choose(w, m):
                for B in choose(w ^ A, m):
                    rest = w ^ A ^ B
                    for size in range(rest.bit_count() + 1):
                        groups[A, B].update(choose(rest, size))
    return groups

def dim(n, groups, fills):
    """Dimension of operators scalar on each listed slice, allowing different scalars."""
    missing = 0
    for (A, B), S in groups.items():
        columns = sorted(S)
        rows = set()
        for k in fills:
            if k < A.bit_count():
                continue
            first = None
            for x in choose(((1 << n)-1) ^ A ^ B, k - A.bit_count()):
                row = tuple(int((x & s) == s) for s in columns)
                if A == B == 0:
                    if first is None:
                        first = row
                    row = tuple(a-b for a, b in zip(row, first))
                rows.add(row)
        missing += len(columns) - rank(sorted(rows))
    return missing

def path(n, r):
    return words(n, [((1 << r)-1) << i for i in range(n-r+1)])

if __name__ == "__main__":
    print(" r   n    k    words    scalar on k    scalar on k and k-1")
    for r in (2, 3, 4, 5):
        for n in (2*r, 2*r+1, 2*r+2):
            g = path(n, r)
            d = sum(map(len, g.values()))
            for k in sorted(set([r-1,r,n-r])):
                s = dim(n, g, [k])
                ss = dim(n, g, [k,k-1])
                print(f"{r:2} {n:3} {k:4} {d:8} {s:14} {ss:22}")
                if k < r:
                    assert s > 2
                else:
                    assert s == (r+1 if n == 2*r else 2)
                    assert ss == 2
    print("Graph checks for degree at most two, n=7, k=3")
    # All labelled simple graphs up to relabelling represented by disjoint paths and cycles.
    def patterns(n, start=(1,0)):
        if n == 0:
            yield ()
        for length in range(1,n+1):
            for cycle in range(1+(length>=3)):
                if (length,cycle) < start:
                    continue
                for tail in patterns(n-length,(length,cycle)):
                    yield ((length,cycle),)+tail
    count = 0
    for parts in patterns(7):
        windows, offset = [], 0
        for length, cycle in parts:
            for j in range(length):
                windows.append(1 << (j+offset))
                if j or cycle:
                    windows.append((1 << (j+offset)) | (1 << ((j-1)%length+offset)))
            if cycle and length == 3:
                windows.append(7 << offset)
            offset += length
        assert dim(7, words(7,windows), [3]) == 2, parts
        count += 1
    print(count, "path/cycle decompositions passed, including three-site triangle terms.")
    print("Two separate three-site cliques on six sites:",dim(6,words(6,[7,56]),[3]))
    assert dim(6,words(6,[7,56]),[3]) == 4
    print("All ranks computed by exact integer elimination.")
