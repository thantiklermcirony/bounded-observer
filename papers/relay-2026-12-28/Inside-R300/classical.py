"""R300. Commuting records for a question asked after the last call."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations, product
from math import comb

import numpy as np


words = list(product(range(2), repeat=3))


def score(weights):
    """Uniform word and bit. Integer weights have equal row sums."""
    weight = sum(weights[0])
    assert all(sum(row) == weight for row in weights)
    return tuple(F(sum(max(sum(row[y] for x, row in zip(words, weights) if x[j] == z)
                           for z in range(2)) for y in range(4)), 8*weight)
                 for j in range(3))


def check_codebooks():
    minima = [100]*4
    count = 0
    for dec in combinations_with_replacement(range(8), 4):
        count += 1
        loss = [0]*4
        for x in range(8):
            distances = sorted((x ^ label).bit_count() for label in dec)
            for j in range(4):
                loss[j] += sum(distances[:j+1])
        minima = list(map(min, zip(minima, loss)))
    assert count == 330 and minima == [4, 12, 28, 48]
    best = [1-F(v, 24*(i+1)) for i, v in enumerate(minima)]
    print("Decoder multisets", count, "rank-only scores", *best)
    for k in range(1, 9):
        n = 2*k-1
        positive = sum(comb(n, j)*F(n-2*j, 2*n) for j in range(k))
        assert 2*positive == comb(n-1, k-1)
        assert 4**(k-1) == 2**(n-1)


def check_paths():
    """All permutations for the intersecting first pair in Classical.md."""
    perm = list(permutations(range(4)))
    tally = Counter()
    for A, B in product(perm, repeat=2):
        edges = []
        for x, y, z in words:
            pair = (x, x+1)
            if y:
                pair = tuple(A[j] for j in pair)
            if z:
                pair = tuple(B[j] for j in pair)
            edges.append(pair)
        if any(set(u) != set(v) and (u[0] == v[0] or u[1] == v[1])
               for u in edges for v in edges):
            continue
        weights = [[int(j in e) for j in range(4)] for e in edges]
        tally[sum(score(weights))/3] += 1
    assert sum(tally.values()) == 24
    assert max(tally) == F(2, 3)
    print("Ordered path cases", sum(tally.values()), "of 576, maximum", max(tally))


def check_family(ops):
    # Use the two seed columns without their common normalization factor.
    rows = []
    for op in ops:
        assert np.array_equal(op.conj().T @ op, np.eye(4))
        rows.append(op[:, :2].flatten())
    V = np.array(rows)
    assert np.array_equal(V @ V.conj().T, 2*np.eye(len(ops)))
    records = []
    for row in rows:
        W = row.reshape(4, 2)
        record = W @ W.conj().T
        assert np.array_equal(record, np.diag(np.diag(record)))
        records.append(np.diag(record).real.astype(int).tolist())
    return records


def check_joint():
    X = np.array([[0, 1], [1, 0]])
    Z = np.diag([1, -1])
    pauli = (np.eye(2), X, Z, X @ Z)
    used = [0, 0]
    ops = []
    for w in words:
        bit = int(sum(w) >= 2)
        ops.append(np.kron(X if bit else np.eye(2), pauli[used[bit]]))
        used[bit] += 1
    individual = score(check_family(ops))
    assert individual == (F(3, 4),)*3
    print("Joint device      individual", *individual, "mean", sum(individual)/3)


def check_sequential():
    gates = (np.eye(4)[:, [3, 1, 2, 0]] @ np.diag([-1j, 1, 1, 1]),
             np.eye(4)[:, [1, 3, 0, 2]] @ np.diag([ 1j, 1, 1, 1]))
    for t in range(1, 4):
        ops = []
        for w in product(range(2), repeat=t):
            op = np.eye(4)
            for x in w:
                op = gates[x] @ op
            ops.append(op)
        rows = check_family(ops)
    for w, row in zip(words, rows):
        assert row == ([1, 0, 1, 0] if w[1] else [0, 1, 0, 1])
    individual = score(rows)
    assert individual == (F(1, 2), F(1), F(1, 2))
    print("Repeated device   individual", *individual, "mean", sum(individual)/3)


if __name__ == "__main__":
    check_codebooks()
    check_paths()
    check_joint()
    check_sequential()
