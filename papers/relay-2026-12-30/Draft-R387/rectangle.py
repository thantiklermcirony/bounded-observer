"""R387. Exact prefix and compression checks, numerical blank returns.

Run with Python 3.11+, assertions enabled, and NumPy.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import asin, comb, cos, pi, prod, sin, sqrt

import numpy as np


def table(a, b):
    """Records in rank order. Each event corresponds to a bit of an integer."""
    m, L = a*b, a+b-1
    particles = {}
    for sites in combinations(range(L+1), a):
        s = sites[::-1]
        I = sum(((1 << (t-a+i+1))-1) << (i*b) for i, t in enumerate(s))
        particles[I] = s
    records = sorted(particles, key=int.bit_count)
    edges = {I: [(x, I | (1 << x)) for x in range(m)
                 if not (I >> x & 1) and (I | (1 << x)) in particles]
             for I in records}
    prefixes = dict.fromkeys(records, 0)
    prefixes[0] = 1
    for I in records:
        for _, J in edges[I]:
            prefixes[J] += prefixes[I]
    suffixes = {records[-1]: 1}
    for I in records[-2::-1]:
        suffixes[I] = sum(suffixes[J] for _, J in edges[I])
    assert suffixes[0] == prefixes[records[-1]]
    counts = {I: prefixes[I]*suffixes[I] for I in records}
    # At fixed rank, compare formula (1) to independent prefix/suffix counts.
    # The ratio after cancelling p^k (1-p)^(m-k) is independent of the record.
    scale = None
    weights = {}
    for I, s in particles.items():
        w = prod((u-v)**2 for u, v in combinations(s, 2))*prod(comb(L, j) for j in s)
        weights[s] = w
        ratio = Q(w, counts[I]*comb(m, I.bit_count()))
        if scale is None:
            scale = ratio
        assert scale == ratio
    assert sum(counts.values()) == (m+1)*suffixes[0]
    return records, particles, edges, counts, weights, prefixes, suffixes


def compression(a, b):
    m, L = a*b, a+b-1
    records, S, edges, counts, W, _, _ = table(a, b)
    trials = 0
    smallest = Q(1)
    total = sum(counts.values())
    for i, j in product(range(a-1), range(b)):
        x, q = i*b+j, a-1-i+j
        A = [I for I in records if any(t == x for t, _ in edges[I])]
        B = [I for I in A if any(t == x+b for t, _ in edges[I | (1 << x)])]
        targets = {S[I] for I in B}
        F_count, G_seen = {}, set()
        for I in A:
            s = S[I]
            r = s[i+1]
            assert s[i] == q and q+1 not in s
            assert (r == q-1) == (s in targets)
            F = s[:i] + (q, q-1) + s[i+2:]
            G = s[:i] + (r+1, r) + s[i+2:]
            assert F in targets and G not in G_seen
            F_count[F] = F_count.get(F, 0)+1
            G_seen.add(G)
            assert sum(F)+sum(G) == 2*sum(s)
            assert W[s]**2 <= (q-r)**4*W[F]*W[G]
            trials += 1
        assert max(F_count.values()) <= L
        pa = Q(sum(counts[I] for I in A), total)
        pb = Q(sum(counts[I] for I in B), total)
        assert L**5 * pb >= pa**2 >= Q(1, (m+1)**2)
        smallest = min(smallest, pb)
    return trials, smallest


def probes(a, b):
    """Exact ordering counts compared with unitary dynamics, in the original gauge."""
    m, tau = a*b, 1/(2*a*b)
    records, _, edges, _, _, prefixes, suffixes = table(a, b)
    n = len(records)
    idx = {I: i for i, I in enumerate(records)}
    T = np.zeros((m, n, n))
    position = np.zeros((m, m))
    for I in records:
        for x, J in edges[I]:
            i, j = divmod(x, b)
            T[x, idx[I], idx[J]] = T[x, idx[J], idx[I]] = sqrt((a+j-i)*(b+i-j))
            position[x, I.bit_count()] += prefixes[I]*suffixes[J]/suffixes[0]
    assert np.max(abs(position.sum(axis=1)-1)) < 1e-12
    K = T.sum(axis=0)
    vals, vecs = np.linalg.eigh(K)

    def state(t):
        return vecs @ (np.exp(-1j*t*vals)*vecs[0])

    pulses = []
    for x in range(m):
        v, u = np.linalg.eigh(T[x])
        pulses.append([(u*np.exp(-1j*sign*tau*v)) @ u.T for sign in (1, -1)])
        # Binary phase-mask average from Section 5.
        M = 1 << (m-1).bit_length()
        avg = sum(sum((-1)**((u & (x ^ y)).bit_count())*T[y] for y in range(m))
                  for u in range(M))/M
        assert np.max(abs(avg-T[x])) < 1e-12

    loss = dict.fromkeys(combinations(range(m), 2), 0.)
    moments = np.zeros((m, 2))
    nodes, quadrature = np.polynomial.legendre.leggauss(m+1)
    for p, mass in zip((nodes+1)/2, quadrature/2):
        v = state(asin(sqrt(p)))
        mid = asin(sqrt(p*cos(tau)+sin(tau/2)**2))
        left, right = state(mid-tau/2), state(mid+tau/2)
        for x in range(m):
            r = [np.vdot(right, pulse @ left) for pulse in pulses[x]]
            assert all(abs(h.imag) < 1e-12 and h.real >= 3/8 for h in r)
            d = (abs(r[0])-abs(r[1]))/2
            slope = sum(position[x, k]*m*comb(m-1, k)*p**k*(1-p)**(m-1-k)
                        for k in range(m))
            strength = T[x].max()
            pred = sin(tau)*cos(tau)**(m-1)*sin(tau*strength)/strength*slope
            assert abs(d-pred) < 1e-12
            moments[x] += mass*d*np.array([1, p])
        for x, y in loss:
            for U, V in product(pulses[x], pulses[y]):
                h = np.vdot(V @ (U @ v), U @ (V @ v))
                assert abs(h.imag) < 1e-12 and h.real >= 7/8
                loss[x, y] += mass*(1-abs(h)**2)/4
    mu = moments[:, 1]/moments[:, 0]
    expected = position @ np.arange(1, m+1)/(m+1)
    assert np.max(abs(mu-expected)) < 1e-11
    cover_loss = []
    for (x, y), value in loss.items():
        i, j = divmod(x, b)
        k, l = divmod(y, b)
        if abs(k-i)+abs(l-j) == 1:
            assert value >= 15/(16*pi**4*m**9*(m+1)**2)
            assert mu[y]-mu[x] >= 1/(m+1)-1e-11
            cover_loss.append(value)
        else:
            assert abs(value) < 1e-12
    print(f"{a}x{b}: {len(cover_loss)} covers, {len(loss)-len(cover_loss)} other pairs,"
          f" smallest mean cover loss {min(cover_loss):.8g}")


if __name__ == "__main__":
    assert __debug__, "Run without -O"
    tests = [compression(a, b) for a in range(1, 7) for b in range(1, 7)]
    print("Exact prefix weights on 36 rectangles through 6x6.")
    print("Compression checks:", sum(v for v, _ in tests))
    print("Smallest integrated consecutive-addability probability:", min(p for _, p in tests))
    for shape in [(1, 5), (2, 3), (3, 2), (3, 3), (3, 4)]:
        probes(*shape)
    print("Signed orientation identities, blank returns and phase-mask averages passed.")
