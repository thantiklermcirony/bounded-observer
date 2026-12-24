"""R96. Linear memory of an unresolved finite batch. Python 3.10+ and NumPy."""
from fractions import Fraction as F
from itertools import combinations, permutations
from functools import lru_cache

import numpy as np

if not __debug__:
    raise RuntimeError("Run without -O")

A = [(6, 8), (7, 8), (7, 9)]
B = [(7, 7), (6, 9), (8, 8)]


def gram(x):
    # Spatial vectors l0,l1,l2 and the common increment d. Units 1/25.
    g = np.zeros((4, 4), dtype=object)
    g[3, 3] = x
    for i in range(3):
        e = 6+i
        g[i, i] = e*e
        g[3, i] = g[i, 3] = (2*e+1-x)*F(1, 2)
        for j in range(i):
            f = 6+j
            z = 24-e-f
            g[i, j] = g[j, i] = (z*z-F(625, 16)-e*e-f*f-2*(e+f+1)+x)*F(1, 2)
    return g


def det(g):
    if len(g) == 1:
        return g[0, 0]
    return sum((-1)**j*g[0, j]*det(np.delete(g[1:], j, axis=1)) for j in range(len(g)))


def polynomial(x):
    return (((1024*x-323968)*x+18436260)*x+671954663)*x-17097958604


def ambiguity():
    # Equality of two quartics follows from five exact evaluations.
    assert all(16384*det(gram(x)) == polynomial(x) for x in range(5))
    assert polynomial(18) < 0 < polynomial(19)
    assert polynomial(F("18.77505964")) < 0 < polynomial(F("18.77505965"))
    basis = np.eye(4, dtype=int)
    lo, hi = basis[:3], basis[:3]+basis[3]
    cycle = [1, 2, 0]
    d = -lo-hi[cycle]
    assert np.array_equal(d, -hi-lo[cycle])
    assert sorted([tuple(sorted((6+i, 7+cycle[i]))) for i in range(3)]) == sorted(A)
    assert sorted([tuple(sorted((7+i, 6+cycle[i]))) for i in range(3)]) == sorted(B)
    T = np.vstack([lo, hi, d])
    for x in [18, 19]:
        g = gram(x)
        assert all(det(g[np.ix_(subset, subset)]) > 0 for subset in ([0], [0, 1], [0, 1, 3]))
        h = T@g@T.T
        E = [6, 7, 8, 7, 8, 9, 11, 9, 10]
        assert all(E[i]**2-h[i, i] == (0 if i < 6 else F(625, 16)) for i in range(9))
        # Diagonal terms are constant, off-diagonal terms affine in x.
        assert min(h[i, i]*h[j, j]-h[i, j]**2 for i, j in combinations(range(9), 2)) > 300
    print("PASS exact A/B ambiguity: quartic, rank-three Gram, null rays, masses, 36 nonparallel pairs")


def rotation(rng):
    r, _ = np.linalg.qr(rng.normal(size=(3, 3)))
    if np.linalg.det(r) < 0:
        r[:, 0] *= -1
    # Independent signs avoid the QR convention for the first two columns.
    flip = rng.choice([-1., 1.], 2)
    return r*np.r_[flip, flip.prod()]


def event(row, rng):
    x, y = np.array(row)/25
    t = 1-(x+y-15/32)/(x*y)
    p = np.array([x, 0, 0])
    q = y*np.array([t, np.sqrt(1-t*t), 0])
    return np.column_stack(([x, y, 1-x-y], np.array([p, q, -p-q])@rotation(rng)))


def measure(events, gains, w):
    # Direct tensor contraction on the transverse axes z and e.
    n = np.stack([w.real, w.imag, 0*w.real], axis=1)
    e = np.stack([-w.imag, w.real, 0*w.real], axis=1)
    Z = np.zeros(len(w), dtype=complex)
    for legs, g in zip(events, gains):
        p = legs[:, 1:]
        u = p[:, 2]-1j*(e@p.T)
        Z += 2*g*(u*u/(legs[:, 0]-n@p.T)).sum(axis=1)
    return Z


def solve(w, Z):
    # Subtract one observation and divide by w-w0 to obtain a strictly proper fit.
    v = (Z[1:]-Z[0])/(w[1:]-w[0])
    s, t = w[1::2, None], w[None, 2::2]
    x, y = v[::2, None], v[None, 1::2]
    L, S = (x-y)/(s-t), (s*x-t*y)/(s-t)
    cond = np.linalg.cond(L)
    b = np.linalg.eigvals(np.linalg.solve(L, S))
    matrix = np.column_stack([np.ones(len(w)), 1/(w[:, None]-b)])
    coefs = np.linalg.lstsq(matrix, Z, rcond=None)[0]
    residues = coefs[1:]
    # At exact data these pairs have zero mismatch. This greedy step is heuristic under noise.
    active = set(range(len(b)))
    daughters = []
    for _ in range(len(b)//4):
        _, i, j = min((abs(b[i]*b[j].conjugate()-1), i, j)
                      for i, j in combinations(sorted(active), 2))
        active.difference_update([i, j])
        if abs(b[i]) < abs(b[j]):
            i, j = j, i
        outer, inner = b[i], b[j]
        amp, low = np.sqrt(abs(residues[[i, j]]/(2*b[[i, j]])))
        k, pz = (amp+low)**2/4, (amp**2-low**2)/4
        v = 2/(abs(outer)+abs(inner))
        if not 0 < v < 1:
            return None, cond
        E = k/np.sqrt(1-v*v)
        p = E*v*outer/abs(outer)
        daughters.append([E, p.real, p.imag, pz])
    photons = []
    for i in sorted(active):
        a = 1/b[i].conjugate()
        h = abs(a)**2
        E = abs(residues[i])*(1+h)/(8*abs(b[i]-a))
        photons.append(E*np.array([1, 2*a.real/(1+h), 2*a.imag/(1+h), (1-h)/(1+h)]))
    records = assign(np.array(photons), np.array(daughters))
    return records, cond


@lru_cache(None)
def allocations(n):
    def options(ids):
        if not ids:
            yield []
        for pair in combinations(ids, 2):
            for tail in options([i for i in ids if i not in pair]):
                yield [pair]+tail
    return np.array(list(options(list(range(2*n)))))


def assign(photons, daughters):
    # Minimize sum of squared total momenta among disjoint partitions, with no source table.
    choices = photons[allocations(len(daughters))]
    residual = choices[:, :, :, 1:].sum(axis=2)+daughters[:, 1:]
    picked = choices[np.argmin((residual**2).sum(axis=(1, 2)))]
    return np.concatenate((picked, daughters[:, None, :]), axis=1)


def error(records, truth):
    if records is None:
        return np.inf
    # Full event matching up to a permutation and an independent photon swap per event.
    D = np.abs(records[:, None]-truth).max(axis=(2, 3))
    S = np.abs(records[:, None]-truth[:, [1, 0, 2]]).max(axis=(2, 3))
    cost = np.minimum(D, S)
    return min(max(cost[i, j] for i, j in enumerate(p)) for p in permutations(range(len(truth))))


def alternatives(w, Z):
    d = len(w)//2
    V = w[:, None]**np.arange(d)
    matrix = np.column_stack((V, -Z[:, None]*V))
    x, slope = np.linalg.solve(matrix, np.column_stack((Z*w**d, -w**d))).T
    # P_0 = lead * Q_0.
    for lead in np.roots([slope[d], x[d]-slope[0], -x[0]]):
        p, q = np.split(x+lead*slope, 2)
        P, Q = np.r_[lead, p[::-1]], np.r_[1, q[::-1]]
        poles = list(np.roots(Q))
        score = 0.
        for _ in range(d//4):
            mismatch, i, j = min((abs(u*v.conjugate()-1), i, j)
                                 for i, u in enumerate(poles) for j, v in enumerate(poles[:i]))
            del poles[i], poles[j]
            score = max(mismatch, score)
        yield score, P, Q


def shorter():
    rng = np.random.default_rng(9602)
    for n in (1, 2, 3):
        trials = 0
        for trial_index in range(80):
            rays = np.array([event(pair, rng) for pair in rng.permutation(A if trial_index % 2 else B)[:n]])
            gains = np.full(n, .6+.8j)
            phi = (np.arange(8*n)+rng.uniform(-.2, .2, 8*n))*np.pi/(4*n)
            w, test = np.exp(1j*phi), np.exp(1j*rng.uniform(0, 2*np.pi, 19))
            score, P, Q = min(alternatives(w, measure(rays, gains, w)), key=lambda fit: fit[0])
            predictions = np.polyval(P, test)/np.polyval(Q, test)
            if max(abs(predictions-measure(rays, gains, test))) < 1.e-5:
                trials += 1
        assert trials >= 76
        print(f"{8*n} perturbed stations, worst holdout error below 1e-5: {trials}/80")


def blanks():
    p1, p2 = F(1, 5), F(3, 5)
    for ix, table in enumerate((A, B)):
        for block in ({6: p1}, {6: p2, 9: p2}):
            blanks = [block.get(i, 1)*block.get(j, 1) for i, j in table]
            assert blanks[0]*blanks[1]*blanks[2] == (p1 if len(block)==1 else p2*p2)
            assert sum(blanks)/3 == (F(59, 75) if ix==1 and 9 in block else F(11, 15))
    print("PASS exact blank probabilities for one of each vs independent row draws")


def trial():
    rng = np.random.default_rng(9601)
    for n in (1, 2, 3):
        w = np.exp(2j*np.pi*np.arange(8*n+1)/(8*n+1))
        rows = []
        for experiment in range(160):
            table = (A if experiment % 2 else B)
            rays = np.array([event(r, rng) for r in rng.permutation(table)[:n]])
            gain = np.full(n, .8+.6j)
            if experiment % 4 >= 2:
                gain = rng.uniform(.6, 1.4, n)*np.exp(1j*rng.uniform(0, 2*np.pi, n))
            truth = rays*abs(gain)[:, None, None]
            y = measure(rays, gain, w)
            clean, cond = solve(w, y)
            noisy, _ = solve(w, y+1.e-8*(rng.standard_normal(len(w))+1j*rng.standard_normal(len(w))))
            rows.append([cond, error(clean, truth), error(noisy, truth)])
        cond, clean, noisy = np.array(rows).T
        assert sum(clean < .01) >= 157 and sum(noisy < .01) >= 100
        print(f"{n} events, {len(w)} stations, median and p99 condition {np.median(cond):.3g}, {np.percentile(cond,99):.3g}")
        print(f"  within 1e-5 clean: {sum(clean < 1e-5)}/160; within 0.01 clean: {sum(clean < .01)}/160; noisy: {sum(noisy < .01)}/160")


if __name__ == "__main__":
    ambiguity()
    blanks()
    shorter()
    trial()
