"""Synthetic instrument checks for R391. Integer Pauli entries and dyadic weights.
Run on Python 3.11 with NumPy. No device observations or input files.
"""
from itertools import product, combinations
from functools import reduce
import numpy as np

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
Z = np.diag([1., -1.]).astype(complex)
P = dict(zip('IXYZ', (I, X, Y, Z)))
kron = np.kron


def pauli(s):
    return reduce(kron, (P[t] for t in s))


def bracket(a, b):
    return 1j * (a @ b - b @ a)


def same(a, b):
    assert np.array_equal(a, b)


def mixed(w):
    return np.diag(w) / sum(w)


def local(n, i, label):
    return 'I' * i + label + 'I' * (n-i-1)


def words(n):
    return [''.join(s) for s in product(P, repeat=n)]


def parity_operators(flags):
    unit = np.eye(len(flags[0]))
    return {s: reduce(np.matmul, (f for f, c in zip(flags, s) if c == 'Y'), unit)
            for s in words(len(flags))}


def table(flags):
    return {s: kron(pauli(s), d) for s, d in parity_operators(flags).items()}


def dot(rho, a, b):
    return np.trace(rho @ a.conj().T @ b).real


def project(rho, s, sign):
    m = (np.eye(len(s)) + sign * s)/2
    return m @ rho @ m


def check_graph(F, n):
    """Reverse labelling by a permutation. Infer groups from explicit histories."""
    rng = np.random.default_rng(391)
    probes = [local(n, i, c) for i in range(n) for c in 'XYZ']
    rng.shuffle(probes)
    dim = len(F[probes[0]])
    # Faithful, visibly polarized, and not diagonal in all the probes.
    rho = mixed([1, 3] * (dim//2))
    rho = (rho + np.diag([3]*(dim//2)+[1]*(dim//2))/(2*dim))/2
    adjacent = {i: {i} for i in range(len(probes))}
    for i, j in combinations(adjacent, 2):
        a, b = (F[probes[k]] for k in (i, j))
        prob = sum(np.trace(project(project(project(rho, a, r), b, s), a, -r)).real
                   for r, s in product((-1, 1), repeat=2))
        assert prob == dot(rho, bracket(a,b), bracket(a,b))/8
        assert prob in (0, .5)
        if prob:
            adjacent[i].add(j)
            adjacent[j].add(i)
    classes = set(tuple(sorted(row)) for row in adjacent.values())
    assert len(classes) == n
    for g in classes:
        assert len(g) == 3
        assert len({next(i for i, c in enumerate(probes[j]) if c != 'I') for j in g}) == 1
    print("36 schedules, explicit A B A probabilities. Groups", sorted(classes))


def route(v, q):
    L = bracket(pauli(v), pauli(q))/2
    if not np.any(L):
        return None
    p = ''.join(b if a == 'I' else a if b == 'I' else 'I' if a == b
                else (set('XYZ') - {a, b}).pop() for a, b in zip(v, q))
    sign = 1 if np.array_equal(pauli(p), L) else -1
    same(sign * pauli(p), L)
    return p, sign


def derivatives(F, H, rho, q):
    G = bracket(H, F[q])
    rates = {p: dot(rho, y, G) for p, y in F.items()}
    k = -dot(rho, F[q], bracket(H, G))
    d = k - sum(x*x for x in rates.values())
    e = G - sum(rates[p] * F[p] for p in rates)
    assert d == dot(rho, e, e) and d >= 0
    return d, rates


def infer(n, deriv):
    """Only measured slopes enter this step. The root convention is fixed."""
    observations = {}
    for v in words(n)[1:]:
        each = {}
        for i, c in enumerate(v):
            if c == 'I':
                continue
            q = local(n, i, 'Z' if c == 'X' else 'X')
            p, s = route(v, q)
            each[i] = deriv[q][1][p]/(2*s)
        if any(each.values()):
            observations[v] = each
    flips = {}
    for root in range(n):
        if root in flips:
            continue
        flips[root] = 1
        for _ in range(n):
            for row in observations.values():
                for i in row.keys() & flips.keys():
                    h = row[i] * flips[i]
                    for j in row:
                        assert abs(row[j]) == abs(h)
                        flips.setdefault(j, int(row[j]/h))
                        assert row[j]*flips[j] == h
    coeff = {}
    for v, row in observations.items():
        d = reduce(lambda a,b:a*b, (flips[i] for i,c in enumerate(v) if c=='Y'), 1)
        i = min(row)
        coeff[v] = row[i]*flips[i]*d
    return [flips[i] for i in range(n)], coeff


def filter_check(n, omega, F):
    """Independent hidden coefficients, with no closure. Actual unread maps."""
    rng = np.random.default_rng(233)
    hidden = {v: sum(int(rng.integers(-2,3))*pauli(h) for h in words(2))
              for v in F}
    H = sum(kron(pauli(v), b) for v, b in hidden.items())
    rho = kron(np.eye(2**n)/2**n, omega)
    assert np.any(H @ rho - rho @ H)
    tally = 0
    for i, c in product(range(n), 'XZ'):
        q = local(n, i, c)
        d, rates = derivatives(F, H, rho, q)
        costs = []
        for v in words(n)[1:]:
            match = route(v, q)
            if match is None:
                continue
            p, s = match
            R = bracket(H, F[q])
            for j, k in product(range(n), 'XZ'):
                U = F[local(n, j, k)]
                unread = (R+U@R@U)/2
                R = unread if p[j] in ('I', k) else R-unread
            weight = -dot(rho, F[q], bracket(H, R))/4
            assert weight == dot(omega, hidden[v], hidden[v])
            a = rates[p]/(2*s)
            costs.append(weight-a*a)
            tally += 1
        assert min(costs) >= 0 and 4*sum(costs) == d
    print(tally, "filtered coefficients with nonstationary hidden state, all residual sums agree.")


def main():
    n = 3
    C, B, R = map(pauli, ('ZI', 'IZ', 'IX'))
    flags = [C, -C, C]
    omega = mixed([1,2,4,9])
    rho = kron(np.eye(8)/8, omega)
    F = table(flags)
    check_graph(F, n)
    h = {'XII': 2, 'ZZI': -3, 'IXY': 4, 'XYZ': -1, 'YYY': 5, 'IYI': -2}
    H = kron(np.eye(8), R) + sum(kron(pauli(v), (C if v.count('Y')%2 == 0 else np.eye(4))) * a
                                 for v,a in h.items())
    assert np.any(H @ rho - rho @ H)
    qs = [local(3,i,c) for i in range(3) for c in 'XZY']
    deriv = {q:derivatives(F, H, rho, q) for q in qs}
    assert all(d == 0 for d, _ in deriv.values())
    flips, coeff = infer(n, deriv)
    assert coeff == h and flips == [1,-1,1]
    print("9 local residuals zero. Inferred orientations", flips)
    print("Reconstructed terms", sorted((v, int(a)) for v,a in coeff.items()))
    # The two signs can be unrelated on disconnected components.
    W = table([C, -C, B])
    G = kron(pauli('ZZI'), C) + kron(pauli('IIX'), B)
    assert all(derivatives(W, G, rho, q)[0] == 0 for q in qs)
    J = G + kron(pauli('IZZ'), C)
    assert derivatives(W, J, rho, 'IXI')[0] == 0
    d = derivatives(W, J, rho, 'IIX')[0]
    assert d > 0
    print("Separate components accepted. Linking unmatched signs gives residual", d)
    # A drift invisible at first order on the paired probes.
    shifted = H + kron(np.eye(8), pauli('XI'))
    defects = [derivatives(F, shifted, rho, q)[0] for q in qs]
    assert defects == [0,0,4]*3
    print("Hidden sign drift, residuals for X Z third-axis per group", list(map(float,defects)))
    filter_check(n, omega, W)


if __name__ == '__main__':
    main()
