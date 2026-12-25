"""R164. Collective calibration, pair locality and signed exchange recovery.

Python 3.10+ and NumPy. All systems, perturbations and controls are constructed.
"""

from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import sqrt

import numpy as np


I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1., -1.]).astype(complex)
P = (I, X, Y, Z)


def kron(items):
    it = iter(items)
    out = next(it)
    for item in it:
        out = np.kron(out, item)
    return out


def site(n, j, op):
    return kron(op if k == j else I for k in range(n))


def swap(n, j, k):
    out = np.zeros((2**n, 2**n), dtype=complex)
    for i in range(2**n):
        flip = ((i >> (n-1-j)) ^ (i >> (n-1-k))) & 1
        out[i ^ (flip << (n-1-j)) ^ (flip << (n-1-k)), i] = 1
    return out


def integral(x):
    """Require exact small real integer entries before rational elimination."""
    assert np.all(x.imag == 0) and np.all(x.real == np.rint(x.real))
    assert np.max(np.abs(x.real)) < 10000
    return x.real.astype(np.int64)


def rank(rows):
    basis = {}
    for raw in rows:
        w = {i: Q(int(x)) for i, x in enumerate(raw) if x}
        while w:
            k = min(w)
            a = w[k]
            if k not in basis:
                basis[k] = {i: v/a for i, v in w.items()}
                break
            for i, b in basis[k].items():
                w[i] = w.get(i, Q(0))-a*b
                if not w[i]:
                    del w[i]
    return len(basis)


def coeff(ops, basis):
    # Traces against the 64 Pauli products, all orthogonal of squared norm 8.
    return integral(np.einsum("aij,bji->ab", ops, basis)/8)


def locality_and_collective():
    labels = list(product(range(4), repeat=3))
    basis = np.stack([kron(P[i] for i in label) for label in labels])
    pair = np.array([0 in label for label in labels])
    assert pair.sum() == 37
    mixed, collective = [], []
    for j in range(3):
        k, l = [s for s in range(3) if s != j]
        for alpha in (1, 2, 3):
            read = site(3, j, P[alpha])
            deriv = 1j*(basis @ read - read @ basis)
            for a, b, c in product((1, 2, 3), repeat=3):
                if a == alpha:
                    continue
                # Four-state contrast (++ - +- - -+ + --).
                # At the two changed sites rho(+) - rho(-) is the Pauli itself.
                ops = [None]*3
                ops[j], ops[k], ops[l] = (I+P[a])/2, P[b], P[c]
                mixed.append(np.einsum("aij,ji->a", deriv, kron(ops)))
    mixed = integral(np.array(mixed))
    assert mixed.shape == (162, 64)
    assert np.array_equal(mixed.T @ mixed, np.diag(384*(~pair)))
    s = np.stack([sum(site(3, j, p) for j in range(3)) for p in (X,Y,Z)])
    projected = coeff(s, basis)
    assert np.array_equal(projected @ projected.T, 3*np.eye(3))
    for a in s:
        g = coeff(1j*(basis @ a - a @ basis), basis)
        # Three times the orthogonal residual, no floating-point division by 3.
        collective.append(3*g - (g @ projected.T) @ projected)
    remainder = np.concatenate(collective, axis=1)
    assert rank(remainder) == 56
    assert rank(remainder[pair]) == 30

    # Exhibit the entire allowed drift space with and without pair locality.
    known = [basis[0], *s, *(swap(3, j, k) for j, k in combinations(range(3), 2))]
    chirality = np.zeros_like(basis[0])
    for perm in permutations((1, 2, 3)):
        inv = sum(perm[i] > perm[j] for i, j in combinations(range(3), 2))
        chirality += (-1)**inv*kron(P[i] for i in perm)
    # Multiply swaps by two to give integral coordinates in the Pauli basis.
    known = coeff(2*np.stack(known + [chirality]), basis)
    assert rank(known) == 8
    assert not np.any(known @ remainder)
    assert not np.any(known[:-1] @ mixed.T)
    assert np.any(known[-1] @ mixed.T)
    print("Three sites: 162 mixed responses on 64 Pauli columns. Rank 27 and nullity 37.")
    print("Collective drift space dimension 8, reduced to 7 by pair locality. Chirality excluded.")


def evolution(h, time):
    """exp(-i t H) for a Hermitian matrix."""
    assert np.allclose(h, h.conj().T, rtol=0, atol=1.e-13)
    w, v = np.linalg.eigh(h)
    return (v*np.exp(-1j*time*w)) @ v.conj().T


def maxrow(a):
    return float(np.max(np.sum(np.abs(a), axis=1)))


def response(a, t):
    """Analytic extension to directed trial matrices. No symmetry imposed."""
    gen = (1j*t)*(np.diag(a.sum(axis=1))-a)
    assert maxrow(gen) <= 0.251
    # Taylor in the small ball, with terms through degree 24.
    u = term = np.eye(len(a), dtype=complex)
    for k in range(1, 25):
        term = (term @ gen)/k
        u = u+term
    out = -(u.diagonal().conj()[:, None]*u).imag/t
    np.fill_diagonal(out, 0)
    return out


def read_full(jmat, field, t):
    """Full Hilbert-space dynamics and actual product-state probabilities."""
    n = len(jmat)
    h = sum(x*p for x,p in zip(field, (X,Y,Z)))
    drift = 0.25*np.eye(2**n, dtype=complex)
    drift += sum(site(n, j, h) for j in range(n))
    for j,k in combinations(range(n), 2):
        drift += jmat[j,k]*swap(n, j, k)
    propagate = evolution(drift, t)
    rotate = evolution(h, t)
    down = rotate @ ((I-Z)/2) @ rotate.conj().T
    up = np.array([1., 0.], dtype=complex)
    first = np.array([1., 1.], dtype=complex)/sqrt(2)
    out = np.zeros_like(jmat)
    for j,k in permutations(range(n), 2):
        read = site(n, j, down)
        p = []
        for s in (+1, -1):
            parts = [up]*n
            parts[j], parts[k] = first, np.array([1., s*1j])/sqrt(2)
            end = propagate @ kron(parts)
            p.append(float(np.vdot(end, read @ end).real))
        assert min(p) > .25 and max(p) < .75
        out[j,k] = (p[0]-p[1])/t
    return out


def invert(y, d, t, steps=16):
    a = np.zeros_like(y)
    for _ in range(steps):
        a = y-(response(a, t)-a)
        np.fill_diagonal(a, 0)
        assert maxrow(a) <= 2*d
    return a


def finite_examples():
    graphs = comparisons = 0
    for n, seed in product(range(2, 6), range(6)):
        jmat = np.zeros((n,n))
        for j,k in combinations(range(n), 2):
            w = ((3*j+4*k+5*seed) % 11)-5
            if seed == 0:
                w = 0
            elif seed == 1 and j+1 != k:
                w = 0
            jmat[j,k] = jmat[k,j] = w/8
        d = max(1., maxrow(jmat))
        t = 1/(16*d)
        y = read_full(jmat, (0.5,-0.25,0.75), t)
        assert maxrow(y-response(jmat,t)) < 1.e-10
        assert maxrow(invert(y, d, t)-jmat) < 1.e-10
        # Directed errors in response units. They can be produced by shifting
        # the two probabilities by opposite amounts, each of magnitude t*|e|/2.
        eps = d/8
        e = np.array([[(-1)**(j+2*k)*eps/(n-1) if j != k else 0.
                       for k in range(n)] for j in range(n)])
        assert abs(maxrow(e)-eps) < 1.e-12
        assert maxrow(invert(y+e, d, t)-jmat) <= (7/3)*eps
        graphs += 1
        comparisons += n*(n-1)
    print(graphs, "constructed graphs on 2 to 5 sites.", comparisons, "ordered-pair contrasts.")
    print("Full versus reduced response and 16-step noiseless recovery: row errors below 1e-10.")
    print("All directed perturbations at D/8 recovered within 7D/24 after 16 steps.")


def bounds():
    # Uniform geometric majorants with x=4 Lambda t <= 1/2.
    x = Q(1, 2)
    q = 4*(x*x/2)/(1-x*x/2)
    r = 4*(x*x/6)/(1-x*x/6)
    assert q == Q(4,7) and r == Q(4,23)
    assert Q(1,2)+Q(1,8)+2*r < 1
    assert 1/(1-q) == Q(7,3)
    # Exactly one exchange of strength pi/t gives only a global sign.
    assert maxrow(evolution(swap(2,0,1), np.pi)+np.eye(4)) < 1.e-12
    print("Exact majorants 4/7, 4/23 and 7/3. Single-time scale alias checked.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    locality_and_collective()
    finite_examples()
    bounds()
    print("PASS. Synthetic examples only.")
