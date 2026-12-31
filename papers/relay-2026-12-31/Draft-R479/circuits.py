"""R479 reconstruction. Integer reconstruction, Laurent moments and physical checks.
Python 3.11 and NumPy 2.3.3. No data files or random draws. Run without -O.
"""
from collections import defaultdict, Counter
from itertools import product
from math import sqrt

import numpy as np

if not __debug__:
    raise RuntimeError("Run without -O")


def profile(v):
    return tuple(map(abs, v))


def within(v, n):
    return all(abs(x) <= m for x, m in zip(v, n))


def parity(v, n):
    return all((x-m) % 2 == 0 for x, m in zip(v, n))


def negate(v):
    return tuple(-x for x in v)


def kernel(rows, budget):
    return {d for d in product(*(range(-m, m+1) for m in budget))
            if all(sum(x*y for x, y in zip(d, col)) == 0 for col in zip(*rows))}


def recover(budget, read):
    known = {(0,)*len(budget)}
    counts = Counter()
    # Lexicographic order extends componentwise order.
    for n in product(*(range(m+1) for m in budget)):
        if not any(n):
            continue
        lower = [v for v in known if within(v, n)]
        sums = {tuple(x+y for x, y in zip(u, v)) for u in lower for v in lower
                if all(abs(x+y) == m for x, y, m in zip(u, v, n))}
        if sums:
            known |= sums
            counts["sums"] += 1
        elif any(parity(u, n) for u in lower):
            counts["parity"] += 1
        else:
            a, g = read(n)
            if not a:
                counts["empty"] += 1
                continue
            i = next(j for j, m in enumerate(n) if m)
            d = tuple(m if j == i else -m*g.get(j, 0) for j, m in enumerate(n))
            assert profile(d) == n
            known.update((d, negate(d)))
            counts["new"] += 1
    return known, counts


def exhaustive(rows, budget):
    K = kernel(rows, budget)

    def structural(n):
        # H is the complete set of possible anchor sums.
        H = [d for d in K if within(d, n) and parity(d, n)]
        if not H:
            return False, {}
        assert len(H) == 2 and profile(H[0]) == n and H[0] == negate(H[1])
        d = H[0]
        # Aggregate the leaves in two arbitrary groups. Their signed sums
        # must exhaust all copies in a single group. Test every possibility.
        parts = [x for x in K if within(x, n)]
        for x in parts:
            for y in parts:
                if all(abs(u)+abs(v) <= m and (u+v-m) % 2 == 0
                       for u, v, m in zip(x, y, n)):
                    assert (x in H and not any(y)) or (y in H and not any(x))
        i = next(j for j, m in enumerate(n) if m)
        return True, {j: -1 if d[i]*x > 0 else 1 for j, x in enumerate(d) if x}

    got, counts = recover(budget, structural)
    assert K == got
    return counts


def spectra(sig):
    h = sqrt(6)/8
    p = sqrt(1-((1+h)/2)**2)
    if sig == 1:
        leaves = [(lam, (1+(sqrt(6)-2*d*7/(3*sqrt(6)))/lam)/4)
                  for d in (-1, 1) for lam in (sqrt(10-28*d/3), -sqrt(10-28*d/3))]
    else:
        leaves = [(sqrt(6)-2*d, .5) for d in (-1, 1)]
    assert all(w > 0 for _, w in leaves) and abs(sum(w for _, w in leaves)-1) < 1e-14
    cs = [(1+h)/2] + [(1+lam/8)/2 for lam, _ in leaves]
    terms = {}
    for j, (lam, w) in enumerate(leaves, 1):
        g = lam/8
        q = sqrt(1-((1+g)/2)**2)
        for e, f in product((-1, 1), repeat=2):
            k = tuple(-e if l == 0 else f if l == j else 0 for l in range(len(cs)))
            a = w*(.25+e*f*(2.5-h-g-h*g)/(16*p*q))
            b = w*(e*(1-h)/(8*p)+f*(1-g)/(8*q))
            terms[k] = (a, 1j*b)
    angles = np.arccos(cs)
    return terms, angles


def physical(sig, terms, angles):
    # Independent route matrices in the two flip sectors, spin then vertex.
    eye, x, z = np.eye(2), np.eye(2)[::-1], np.diag([1., -1.])
    v = np.array([2, 1, 1, 1, 1])/sqrt(8)
    u = np.sqrt([(1+sqrt(5/54))/2, (1-sqrt(5/54))/2])
    R = np.kron(2*np.outer(v, v)-np.eye(5), np.eye(4))
    X, H = np.kron(x, eye), np.kron(x, x)

    def step(a):
        S = np.zeros((20, 20))
        blocks = (X, -a*H, -H, -X, (-2*X+sqrt(5)*np.kron(z, np.diag([1, sig])))/3)
        for j, b in enumerate(blocks):
            S[4*j:4*j+4, 4*j:4*j+4] = b
        return (np.eye(20)-1j*R)@(np.eye(20)+1j*S)/2

    L, D = step(-1), step(1)
    left = right = np.kron(v, np.kron(u, eye[0]))
    for t in range(257):
        a, b = sum(np.array(pair)*np.exp(1j*t*np.dot(k, angles))
                   for k, pair in terms.items())
        Z = np.vdot(left, right)
        assert abs(Z.real-a) < 1e-11 and abs(Z.imag-b) < 1e-11
        left, right = L@left, D@right


def moments(rows, n, odd, terms):
    # Multiply Laurent polynomials directly, matching opposite exponents at the end.
    copies = [(j, int(j in odd and k == 0)) for j, m in enumerate(n) for k in range(m)]
    dim = len(next(iter(terms)))*len(rows[0])
    def poly(j, k):
        return {tuple(x*y for x in rows[j] for y in d): v[k] for d, v in terms.items()}
    value = {(0,)*dim: 1}
    for copy in copies[:-1]:
        nxt = defaultdict(complex)
        for u, a in poly(*copy).items():
            for v, b in value.items():
                nxt[tuple(x+y for x, y in zip(u, v))] += a*b
        value = nxt
    result = sum(b*value.get(negate(u), 0) for u, b in poly(*copies[-1]).items())
    assert abs(result.imag) < 1e-12
    return result.real


def direct(rows, budget, terms):
    def read(n):
        a = moments(rows, n, [], terms)
        z = sum(n)
        if abs(a) < 1e-13:
            return False, {}
        assert a >= 16**(1-z)-1e-13
        assert abs(a-sum(x**z for x, y in terms.values())) < 1e-12
        b = -sum(x**(z-2)*y*y for x, y in terms.values()).real
        assert b > 16**(1-z)/9
        active = [j for j, m in enumerate(n) if m]
        out = {}
        for j in active[1:]:
            val = moments(rows, n, [active[0], j], terms)
            assert abs(abs(val)-b) < 1e-12
            out[j] = 1 if val > 0 else -1
        return True, out

    got, counts = recover(budget, read)
    assert got == kernel(rows, budget)
    return counts


if __name__ == "__main__":
    count, checks = 0, Counter()
    for choices, m in [([(i,) for i in range(1, 10)], (4, 4)),
                       ([(i,) for i in range(1, 7)], (2, 2, 2)),
                       ([(i,) for i in range(1, 7)], (1, 1, 1, 1)),
                       ([(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)], (2, 1, 1, 1))]:
        for R in product(choices, repeat=len(m)):
            checks.update(exhaustive(R, m))
            count += 1
    print("Exact structural tests", count, "matrices", sum(checks.values()), "profiles")
    print(sorted(checks.items()))
    for sigma in (1, -1):
        terms, angles = spectra(sigma)
        physical(sigma, terms, angles)
        print("Source", sigma, "physical step through tick 256 passed")
        for rates in [(1, 1, 2), (1, 1, 3), (1, 1, 3, 5), (1, 1, 5, 3),
                      (1, 1, 2, 2), (1, 2), (2, 3)]:
            rows = [(r,) for r in rates]
            budget = (rates[1], rates[0]) if len(rates) == 2 else (1,)*len(rates)
            direct(rows, budget, terms)
            a = moments(rows, budget, [], terms)
            b = moments(rows, budget, [0, len(rows)-1], terms)
            print(" rates", rates, "budget", budget, "F, G pair", "%.10f %.10f" % (a, b))
        direct([(1, 0), (0, 1), (1, 1)], (1, 1, 1), terms)
    print("Direct Laurent reconstruction passed. Empty and disjoint cases included.")
