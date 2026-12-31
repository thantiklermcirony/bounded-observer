"""Exact support search for the singular instruments of Forward.md."""

from itertools import combinations
from math import comb


def letters(d):
    """Each column is the set of row indices where its raw entry is 1."""
    n = d - 1
    if n == 1:
        return [{0: {1}}, {1: {0, 1}}]
    matrices = [{n: {1, 2}}, {n - 1: {1}, n: {0}}]
    for i in range(1, n):
        matrix = {k: {k} for k in range(1, i)}
        matrix[i] = {i + 1}
        if i == 1:
            matrix[0] = {1}
        if i < n - 1:
            matrix[n] = {i + 2}
        matrices.append(matrix)
    return matrices


def first_depth(d):
    matrices = letters(d)
    assert len(matrices) == d
    diagonal = [0] * d
    for matrix in matrices:
        assert len(matrix) < d  # at least one zero column
        for x, y in combinations(matrix.values(), 2):
            assert x.isdisjoint(y)  # each Gram matrix is diagonal
        for col, rows in matrix.items():
            diagonal[col] += len(rows)
    assert min(diagonal) > 0  # normalization preserves positive entries

    # Each state is an entire support. All amplitudes are positive there.
    # Union coordinates within a support to detect overlap components.
    component = list(range(d))
    frontier = {frozenset({0})}
    seen = set()
    depth = 0
    while frontier:
        seen.update(frontier)
        for support in frontier:
            labels = {component[j] for j in support}
            if len(labels) > 1:
                component = [min(labels) if k in labels else k for k in component]
        if len(set(component)) == 1:
            # All basis rays are already reachable, so spanning is exact.
            assert all(frozenset({j}) in seen for j in range(d))
            return depth
        children = set()
        for support in frontier:
            for matrix in matrices:
                child = frozenset().union(*(matrix.get(j, ()) for j in support))
                if child and child not in seen:
                    children.add(child)
        frontier = children
        depth += 1
    raise AssertionError("orbit stabilized before connecting")


if __name__ == "__main__":
    print(" d   letters   first depth   binom(d,2)+1")
    for dimension in [*range(2, 13), 16, 24, 32, 64]:
        observed = first_depth(dimension)
        expected = comb(dimension, 2) + 1
        assert observed == expected
        print(f"{dimension:2}   {len(letters(dimension)):7}   {observed:11}   {expected:12}")
