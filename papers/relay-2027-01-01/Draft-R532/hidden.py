"""Finite checks for Hidden.md using Python 3.10+ and NumPy.

No inputs or writes. The probabilities and integer bounds use exact arithmetic.
The independent matrix controls use floating-point arithmetic. For longer words
all output sign choices follow by swapping the two coordinate rows at each
flipped bit. The script tests this equivariance and uses the zero-word orbit
instead of materializing an exponential joint density matrix.
"""
from fractions import Fraction as F
from itertools import product, combinations
from math import sqrt
import numpy as np

TOL = 5e-10


def same(a, b):
    np.testing.assert_allclose(a, b, atol=TOL, rtol=0)


def count(n):
    if n == 1:
        return 1
    return 2**(n//2 + 1) - int(n % 2 == 0)


def check_bounds():
    # Integer optimization over all partitions by dynamic programming.
    for n in range(2, 129):
        m = n // 2
        best = [0]
        for size in range(1, n+1):
            best.append(max(best[size-k] + 2**k - 1 for k in range(1, min(m, size)+1)))
        assert 1 + best[-1] == count(n)
        for b in range(m+1, n):
            assert F(b, n * 2**(n-b)) > F(1, count(n))


def branches(n):
    """Return (missing indices, unnormalized h, (flip, joint mass) list)."""
    m = n//2
    p = F(1, count(n))
    blocks = [list(range(m)), list(range(m, 2*m))]
    odd = n % 2 == 1
    d = F(1, 2**m)
    k2 = (n*(1-d)-1)/m if odd else F(1)
    assert k2 > 0
    for j in range(2):
        h = np.zeros(n)
        h[blocks[1-j]] = sqrt(k2)
        if odd:
            h[-1] = 1
        moves = [(v << (j*m), p) for v in range(1, 2**m)]
        if not odd:
            moves.append((0, p/2))
        yield blocks[j], h, moves
    if odd:
        assert (1-d)/(m*k2+1) == F(1, n)
        yield [n-1], np.r_[np.ones(m), -np.ones(m), 0], [(0, p), (1 << (n-1), p)]


def honest(n, u):
    """Output coordinates with plus rows first and minus rows last."""
    return np.arange(n) + n*((u >> np.arange(n)) & 1)


def check_menu(n):
    plans = list(branches(n))
    weights = [sum(prob for _, prob in moves) for _, _, moves in plans]
    assert sum(weights) == 1
    if n % 2:
        d = F(1, 2**(n//2))
        assert weights == [(1-d)/2, (1-d)/2, d]
    else:
        assert weights == [F(1, 2)]*2

    # Construct an orthonormal basis of H from the pair differences plus two
    # independent patterns in the allowed sum plane. Each row is an effect bra.
    plane = np.column_stack([h for _, h, _ in plans[:2]])
    generators = np.column_stack([np.vstack([np.eye(n), -np.eye(n)]),
                                  np.vstack([plane, plane])])
    assert np.linalg.matrix_rank(generators) == n+2
    W, _ = np.linalg.qr(generators)
    same(W.T @ W, np.eye(n+2))
    effects = W[:, :, None]*W[:, None, :]
    same(effects.sum(axis=0), np.eye(n+2))
    # Every bit flip preserves H, so all words have the same geometry.
    for i in range(n):
        swapped = W.copy()
        swapped[[i, i+n]] = swapped[[i+n, i]]
        same(swapped, W @ (W.T @ swapped))

    flip_mass = {}
    for missing, h, moves in plans:
        mask = sum(1 << i for i in missing)
        assert list(np.flatnonzero(h == 0)) == missing
        for v, prob in moves:
            assert (v & ~mask) == 0
            flip_mass[v] = flip_mass.get(v, F(0)) + prob
    assert len(flip_mass) == count(n)
    assert set(flip_mass.values()) == {F(1, count(n))}
    assert sum(flip_mass.values()) == 1

    if n <= 7:
        cases = range(2**n)
        channel = np.zeros((2**n, 2**n))
    else:
        cases = [0, 1, 2**n-1, int('10'*(n//2), 2)]

    for u in cases:
        good = honest(n, u)
        bad = honest(n, u ^ (2**n-1))
        rho = np.zeros((n+2, n+2))
        # Wrong rows define K_u. Its two free directions recover exactly
        # the missing groups by proportionality of the correct functionals.
        _, sv, vh = np.linalg.svd(W[bad], full_matrices=True)
        assert sv.min() > TOL
        restricted = W[good] @ vh[n:].T
        assert restricted.shape == (n, 2)
        for i, j in combinations(range(n), 2):
            proportional = abs(np.linalg.det(restricted[[i, j]])) < TOL
            assert proportional == any(i in group and j in group for group, _, _ in plans)
        for (missing, h, moves), mass in zip(plans, weights):
            y = np.zeros(2*n)
            y[good] = h / np.linalg.norm(h)
            state = W.T @ y
            same(W @ state, y)
            same(state @ state, 1)
            rho += float(mass)*np.outer(state, state)
            active = np.flatnonzero(np.abs(W @ state)**2 > TOL)
            for v, prob in moves:
                x = u ^ v
                if n <= 7:
                    channel[u, x] += float(prob)
                # Every reader returns the same label sign at any given port.
                # The anchor is +. Verify every tested pair and active outcome.
                signs = 1-2*((x >> np.arange(n)) & 1)
                tables = np.tile(np.r_[1, signs], (3, 1))
                assert tables[:, 0].prod() == 1
                for j, k in combinations(range(3), 2):
                    assert np.all(tables[j, 1:] * tables[k, 1:] == 1)
                for row in active:
                    assert np.all(tables[:, 1 + row % n] == 1-2*(row//n))
        same(np.trace(rho), 1)
        assert np.linalg.matrix_rank(rho, tol=TOL) == 2
        probs = np.einsum("kij,ji->k", effects, rho)
        same(probs[good], 1/n)
        same(probs[bad], 0)

    if n <= 7:
        same(channel.sum(axis=0), 1)
        same(channel.sum(axis=1), 1)
        same(channel.max(axis=0).mean(), 1/count(n))
        assert np.all(np.count_nonzero(channel, axis=0) == count(n))
    else:
        # Translation by all inputs of a uniform source gives the full
        # posterior at the zero output. Every other posterior is a translate.
        posterior = [flip_mass.get(u, F(0)) for u in range(2**n)]
        assert sum(posterior) == 1 and max(posterior) == F(1, count(n))
    print(f"n={n:2d}  D={n+2:2d}  equiprobable inputs={count(n):3d}  "
          f"optimal success={1/count(n):.10f}")


if __name__ == "__main__":
    check_bounds()
    print("Both integer bound cases verified through n=128.")
    for length in (*range(2, 8), 8, 9, 15, 16):
        check_menu(length)
    print("All matrix, branch, channel and comparison checks passed.")
