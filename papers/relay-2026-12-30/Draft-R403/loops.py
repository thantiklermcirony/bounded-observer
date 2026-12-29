"""R403. Finite Clifford routes, commuting stations and clock tests.

NumPy only. Small synthetic models. The graph is recovered from sign orbits,
commutator orders and full-influence tests, separately from the construction.
"""
from math import comb, gcd, pi, sqrt
from functools import reduce

import numpy as np

I = np.eye(2, dtype=complex)
X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
TOL = 5e-9
rng = np.random.default_rng(403)


def near(a, b):
    np.testing.assert_allclose(a, b, rtol=0., atol=TOL)


def norm(a):
    return np.linalg.norm(a)/sqrt(len(a))


def comm(a, b):
    return a@b-b@a


def q(a, b):
    return norm(comm(a, b))**2/4


def spectrum(d, alternate):
    if alternate and d == 3:
        return {-7: 1/16, -1: 7/16, 1: 7/16, 7: 1/16}
    if alternate and d == 4:
        return {-8: 1/64, -2: 1/4, 0: 15/32, 2: 1/4, 8: 1/64}
    return {2*j-d: comb(d, j)/2**d for j in range(d+1)}


def route(d, b, alternate=False, extra=False, mix=False):
    # b bounds the number of tensor factors in a term of the sharp examples.
    # The mixed runs separately test station relations without a locality bound.
    na, nb = (b, 0) if d == 1 else (b, b-1 if d == 2 else b)
    n = na+nb
    A, B = list(range(na)), list(range(na, n))
    hidden = list(range(n, n+max(0, (d-2)//2)))
    nsys = n+len(hidden)+int(extra)
    assert 2 <= nsys <= 7
    size = 1 << nsys
    ident = np.eye(size)
    weights = []

    def word(xs=(), zs=()):
        assert not set(xs) & set(zs)
        ops = [X if j in xs else Z if j in zs else I for j in range(nsys)]
        weights.append(len(xs)+len(zs))
        return reduce(np.kron, ops)

    # Every K contains X on either all of a color or none of it.
    ks = [word(A)]
    if d == 2:
        ks.append(word(B, [A[0]]))
    elif d >= 3:
        if not hidden:
            ks.append(word(zs=[A[0], B[0]]))
        else:
            ks.append(word([hidden[0]], [A[0]]))
            for u, v in zip(hidden, hidden[1:]):
                ks += [word(zs=[u]), word([u, v])]
            if d % 2:
                ks += [word(zs=[hidden[-1]]), word([hidden[-1]], [B[0]])]
            else:
                ks.append(word(zs=[hidden[-1], B[0]]))
        ks.append(word(B))
    assert len(ks) == d and max(weights) == b
    for j, k in enumerate(ks):
        near(k@k, ident)
        for i in range(j):
            near(q(ks[i], k), float(j == i+1))

    coeff = [sqrt(j*(d+1-j)) for j in range(1, d+1)]
    if alternate:
        if d == 3:
            coeff = [sqrt(7), 6., sqrt(7)]
        elif d == 4:
            coeff = [2., sqrt(30), sqrt(30), 2.]
        else:
            raise ValueError(d)
    h = sum(c*k/2 for k, c in zip(ks, coeff)).astype(complex)
    signs = [word(zs=[i]) for i in range(n)]
    # Relative labels are stationary. Check their sector dimensions explicitly.
    labels = []
    for group in [A, B]:
        for i in group[1:]:
            r = signs[group[0]]@signs[i]
            near(comm(h, r), 0.)
            labels.append((r.diagonal().real > 0).astype(int))
            if mix:
                h += rng.uniform(-.17, .17)*r
    code = sum((1 << i)*v for i, v in enumerate(labels))
    multiplicity = np.bincount(code, minlength=1 << len(labels))
    assert len(labels) == n-(1 if d == 1 else 2)
    assert np.all(multiplicity == 2**((d+2)//2+int(extra)))
    if extra:
        # A further sign sharing the representative of A has a moving factor.
        # It may send qualifying edges into the component without receiving any.
        h += 11*word(zs=[nsys-1])/2
        signs.append(signs[0]@word([nsys-1]))
    if mix:
        # A common random change of coordinates hides all displayed Pauli factors.
        u = np.linalg.qr(rng.normal(size=h.shape)+1j*rng.normal(size=h.shape))[0]
        h = u@h@u.conj().T
        signs = [u@s@u.conj().T for s in signs]
    return h, signs, A, B, coeff


class Motion:
    def __init__(self, h):
        self.e, self.v = np.linalg.eigh(h)
        self.h = h

    def at(self, time):
        u = (self.v*np.exp(-1j*time*self.e))@self.v.conj().T
        return lambda s: u.conj().T@s@u

    def measure(self, s):
        # Nonzero gaps in these examples are integers. Mixed sector energies
        # need not be integers. Drop only numerical noise after diagonalization.
        p = abs(self.v.conj().T@s@self.v)**2/len(s)
        i, j = np.where(p > 1e-16)
        w = self.e[i]-self.e[j]
        ticks = np.rint(w).astype(int)
        near(w, ticks)
        keys, idx = np.unique(ticks, return_inverse=True)
        mu = dict(zip(keys.tolist(), np.bincount(idx, weights=p[i,j])))
        near(sum(mu.values()), 1.)
        return mu

    def first_orders(self, signs, j, count):
        # Normalize derivatives to keep the finite examples well scaled.
        v = signs[j]
        orders = np.full(len(signs), -1, dtype=int)
        for k in range(count):
            for i, si in enumerate(signs):
                if orders[i] == -1 and norm(comm(si, v)) > 1e-7:
                    orders[i] = k
            if np.all(orders >= 0):
                break
            v = 1j*comm(self.h, v)
            scale = norm(v)
            if scale < 1e-13:
                break
            v = v/scale
        return orders


def recover(motion, signs):
    n = len(signs)
    graph = np.zeros((n, n), dtype=bool)
    orders = np.zeros((n, n), dtype=int)
    measures = []
    times = []
    for j, s in enumerate(signs):
        law = motion.measure(s)
        measures.append(law)
        orders[:, j] = motion.first_orders(signs, j, len(law))
        assert (orders[:, j] > 0).all()
        gaps = np.diff(sorted(law))
        # At a maximal-order zero consecutive phases have opposite signs.
        # For these integer spectra the only possible first time is pi/gcd.
        k = reduce(gcd, gaps)
        t = pi/k
        if not np.all((gaps//k) % 2 == 1):
            times.append(None)
            continue
        last = motion.at(t)(s)
        for i, si in enumerate(signs):
            if i != j and orders[i, j]+1 == len(law) and abs(q(si, last)-1.) < TOL:
                graph[i, j] = True
        times.append(t if graph[:, j].any() else None)
    np.testing.assert_array_equal(orders, orders.T)
    reach = graph | np.eye(n, dtype=bool)
    for k in range(n):
        reach |= reach[:, [k]] & reach[[k], :]
    return graph, reach & reach.T, orders, measures, times


def check(d, b, alternate=False, extra=False, mix=False):
    h, signs, a, second, coeff = route(d, b, alternate, extra, mix)
    n = len(a)+len(second)
    assert n == b if d == 1 else n == 2*b-int(d == 2)
    motion = Motion(h)
    graph, strong, orders, laws, times = recover(motion, signs)
    ideal = spectrum(d, alternate)
    colors = np.array([0]*len(a)+[1]*len(second))
    cross = colors[:, None] != colors[None, :]
    expected = cross if d >= 2 else ~np.eye(n, dtype=bool)
    np.testing.assert_array_equal(graph[:n, :n], expected)
    assert strong[:n, :n].all()
    np.testing.assert_array_equal(orders[:n, :n], np.where(cross, d, 1))
    for law in laws[:n]:
        assert law.keys() == ideal.keys()
        for w in ideal:
            near(law[w], ideal[w])
    tick = times[0]
    near(tick, pi/2)
    near(times[:n], tick)
    if extra:
        assert not strong[n, :n].any() and not graph[:, n].any()
        np.testing.assert_array_equal(graph[n, :n], colors == 1)
        assert len(laws[n]) > len(ideal)

    # Independently recover all odd components from the station matrices.
    main = signs[:n]
    flips = [(h-s@h@s)/2 for s in main]
    first, last = flips[0], flips[-1]
    ident = np.eye(len(h))
    shared = [first] if d == 1 else [first, last]
    for i, s in enumerate(main):
        near(flips[i], shared[colors[i]])
        near(comm(s, h-sum(shared)), 0.)
        for j, odd in enumerate(shared):
            near(s@odd@s, (-1 if colors[i] == j else 1)*odd)
    for odd in shared:
        near(odd@odd, (coeff[0]/2)**2*ident)
    near(first@last, (-1 if d == 2 else 1)*last@first)

    root = main[0]
    remote = motion.at(tick)(root)
    near(motion.at(2*tick)(root), (-1)**d*root)
    for ratio in (0., .23, .61, 1., 1.4, 2., 3.):
        t = ratio*tick
        step = motion.at(t)
        evolved = [step(s) for s in main]
        c = sum(v*np.cos(w*t) for w, v in ideal.items())
        shift = sum(v*np.cos(w*(t-tick)) for w, v in ideal.items())
        products = [root@evolved[0], remote@step(remote)]
        for j, s in enumerate(evolved):
            near(main[j]@s, products[colors[j]])
        influences = np.array([[q(si, sj) for sj in evolved] for si in main])
        near(influences, np.where(cross, shift**2, 1-c**2))
    return n*(n-1), int(graph.sum())


if __name__ == "__main__":
    # All sharp local models use the minimum number of hidden qubits.
    trials = [(1, b) for b in (2, 3, 5)] + [(2, b) for b in (2, 3, 4)]
    trials += [(d, 2) for d in range(3, 10)] + [(d, 3) for d in range(3, 6)]
    scores = [check(d, b) for d, b in trials]
    print("Sharp examples: 3 cliques, 3 anticommuting pairs of colors, 10 commuting pairs.")
    print("d=1..9, up to 7 qubits, station counts and hidden-sector dimensions passed.")
    for d in (3, 4):
        for extra in (False, True):
            scores.append(check(d, 2, alternate=True, extra=extra, mix=True))
    print("4 scrambled nonuniform spectra passed, including 2 one-way extensions.")
    print(f"{sum(x for x, y in scores)} ordered station pairs in the main components.")
    print(f"{sum(y for x, y in scores)} qualifying directed edges across all models.")
    print("Common times, colors, influence curves, relative labels and odd terms passed.")
