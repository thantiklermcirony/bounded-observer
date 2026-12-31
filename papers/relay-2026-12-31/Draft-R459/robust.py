"""R459. Exact reconstruction, analytical error bounds, synthetic local check."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import exp, log, comb
import numpy as np


def count_block(values):
    """Use only normalized power sums to decide where to stop."""
    e = [F(1)]
    for k in range(1, 257):
        moment = sum(b**k for b in values)
        if k == 1:
            p = [F(0)]
        p.append(moment)
        z = sum((-1)**(i-1)*e[k-i]*p[i] for i in range(1, k+1))/k
        if z == 0:
            return k-1
        assert z > 0
        e.append(z)
    raise AssertionError("test bound exceeded")


def flip_sizes(count):
    sizes = []
    while len(count) > 1:
        w = min(t for t in count if t)
        sizes.append(w)
        new = Counter()
        while count:
            t = min(count)
            assert count[t+w] >= count[t]
            n = count[t]
            new[t] += n
            for j in (t, t+w):
                count[j] -= n
                if not count[j]:
                    del count[j]
        count = new
    assert count == {0: 1}
    return tuple(sizes)


def inverse():
    # Pair energies in units of ln 2, with single-site fields.
    trials = orders = 0
    for k in range(1, 7):
        for weights in combinations_with_replacement(range(1, 6), k):
            bins = {}
            for bits in product((0, 1), repeat=k):
                t = sum(a*b for a, b in zip(weights, bits))
                E = sum((-1)**i*b for i, b in enumerate(bits))
                E -= sum(u*v for u, v in zip(bits, bits[1:]))
                bins.setdefault(t, []).append(F(2)**(-E))
            assert bins[0] == [1]
            count = Counter({t: count_block(b) for t, b in bins.items()})
            orders = max(orders, max(count.values())+1)
            assert sum(count.values()) == 2**k and flip_sizes(count) == weights
            trials += 1
    assert trials == comb(11, 5)-1
    print("Exact positive lists, 1..6 active sites, flips 1..5")
    print("Recovered", trials, "of", trials, "lists. Largest stopping order", orders)


def accuracy():
    # Independent repetitions. Decision bands [0.24,0.26].
    m = F(1, 100)-F(1, 1000)
    assert F(23, 27)**3 > F(3, 5)
    assert F(27, 23) < F(3, 2)
    print("Two-temperature box minimum ratio", F(23, 27)**3, "> 3/5")
    print("Single-temperature box maximum ratio 27/23 < 3/2")
    n = 65536
    for temps in (1, 2):
        bound = 8*temps*exp(-2*n*float(m*m))
        assert bound < 0.0004
        print("Temperatures", temps, "launches", temps*n, "error bound %.10f" % bound)
    # Specific 2 versus 4 spin alternative. Fixed visible X test.
    def poly(t):
        return t**4-4*t**3-4*t**2+8*t-8
    lo, hi = F(457559896, 10**8), F(457559897, 10**8)
    assert poly(lo) < 0 < poly(hi)
    Smax = hi**2+2*hi-2
    Vmin = lo**6-6*hi**4+9*lo**2-2+2*lo**3-6*hi
    Wmin = Vmin*(2/Smax)**3
    assert Wmin > 2 and F(3, 4)*Wmin/(2+Wmin) > F(4159, 10000)
    assert F(4159, 10000) - F(395, 1000) > F(2, 100)
    print("One X read per launch, 16384 launches, error <= %.10f"
          % exp(-2*16384*0.019**2))
    print("Three-spin locking control at beta_min=1")
    for J in (1, 3, 10, 20):
        print("J", J, "TV upper bound %.10g" % (1/(1+exp(2*J))))


def local_check():
    # Degenerate A. Exchange mixes configurations inside each level.
    # Spectator field and couplings need not commute with one another.
    I, Z, X = np.eye(2), np.diag([-1., 1.]), np.array([[0., 1.], [1., 0.]])
    def site(mapping):
        M = np.eye(1)
        for i in range(4):
            M = np.kron(M, mapping.get(i, I))
        return M
    exch = (site({0:X, 1:X})-site({0:X@Z, 1:X@Z}))/2
    assert np.allclose(exch, exch.T)
    active = sum(site({i: Z}) for i in range(3))
    states = tuple(product((-1, 1), repeat=4))
    def width(M):
        ev = np.linalg.eigvalsh(M)
        return ev[-1]-ev[0]
    checked = 0
    for field in (0., 1., 30., 100.):
        terms = [({0, 1}, 0.13*exch), ({2}, -0.19*site({2: Z})),
                 ({1, 3}, 0.11*site({1: Z, 3: X})), ({3}, field*site({3: Z}))]
        H = sum(M for _, M in terms)
        assert np.max(abs(H@active-active@H)) < 1e-12
        for beta in (0.1, 0.3, 1., 2.):
            for j in range(4):
                rows = [i for i, z in enumerate(states) if z[:3].count(1) == j]
                L = max(sum(width(M) for T, M in terms
                            if T & {k for k in range(3) if states[i][k] == 1})
                        for i in rows)
                ev = np.linalg.eigvalsh(H[np.ix_(rows, rows)])
                logz = np.logaddexp.reduce(-beta*ev)
                if j == 0:
                    base = logz
                assert abs(logz-base-log(comb(3, j))) <= beta*L+1e-11
                checked += 1
    print("Local width checks", checked, "with exchange and a spectator field up to 100")


if __name__ == "__main__":
    inverse()
    accuracy()
    local_check()
