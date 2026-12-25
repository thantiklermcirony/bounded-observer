"""R164. Product probes and hidden interactions, all examples constructed.

Python 3.10+ and NumPy. Integer/rational identities are checked separately
from double precision examples. No timing or device data are used.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, sqrt
import numpy as np

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
Z = np.diag([1, -1]).astype(complex)
pauli = I, X, Y, Z
tol = 3e-10


def check(a, b):
    assert np.allclose(a, b, atol=tol, rtol=tol)


def kron(seq):
    it = iter(seq)
    out = next(it)
    for x in it:
        out = np.kron(out, x)
    return out


def site(n, j, op):
    return kron(op if k == j else I for k in range(n))


def field(n, weights, op):
    return sum(x*site(n, j, op) for j, x in enumerate(weights))


def profiles(n):
    return field(n, [1]*n, X), field(n, range(1, n+1), Z)


def comm(a, b):
    return a @ b - b @ a


def norm2(x):
    return np.vdot(x, x).real/len(x)


def time(h, t):
    w, v = np.linalg.eigh(h)
    return (v*np.exp(-1j*t*w)) @ v.conj().T


def relative(k, a, s, u):
    return time(k, -s-u) @ time(k+a, u) @ time(k, s)


def column(r):
    return np.asarray(r, dtype=complex)/np.linalg.norm(r)


def slope(k, a, psi):
    b = 1j*comm(k, a)
    def mean(h):
        return np.vdot(psi, h @ psi).real
    return mean(a @ b+b @ a)-2*mean(a)*mean(b)


def tests_graph(rng):
    # A known chain, a separate bonded pair and a singleton.
    n = 6
    def term(i, j, a, b):
        return site(n, i, a) @ site(n, j, b)
    k = (term(0, 1, X, Z)+0.8*term(1, 2, Y, X)+0.7*term(3, 4, Z, Y)
         +0.3*field(n, range(1, n+1), Y))
    q = [[column(rng.normal(size=2)+1j*rng.normal(size=2)) for _ in range(2)]
         for _ in range(n)]
    pairs = list(combinations(range(n), 2))
    choices = [()] + [(j,) for j in range(n)] + pairs
    states = {c: kron(q[j][int(j in c)] for j in range(n)) for c in choices}
    edges, deriv = set(), set()
    for a in profiles(n):
        w = relative(k, a, 0.371, 0.193)
        p = {c: abs(np.vdot(psi, w @ psi))**2 for c, psi in states.items()}
        b = 1j*comm(k, a)
        ab = a @ b+b @ a
        g = {c: (np.vdot(v, ab @ v).real
                 -2*np.vdot(v, a @ v).real*np.vdot(v, b @ v).real)
             for c, v in states.items()}
        check(g[()], slope(k, a, states[()]))
        for i, j in pairs:
            det = p[()]*p[i, j]-p[i,]*p[j,]
            mixed = g[()]+g[i, j]-g[i,]-g[j,]
            if abs(det)>1e-8:
                edges.add((i, j))
            else:
                assert abs(det)<tol
            if abs(mixed)>1e-8:
                deriv.add((i, j))
            else:
                assert abs(mixed)<tol
    assert deriv == {(0, 1), (1, 2), (3, 4)}
    assert edges == deriv | {(0, 2)}
    print("Six spins,", 2*len(states), "probabilities. Components 012 / 34 / 5.")
    print("The finite comparison sees 02 through 1. The derivative does not.")


def catalan(m):
    return comb(2*m, m)//(m+1)


def rank_exact(rows):
    basis = {}
    for row in rows:
        a = {i: Q(int(x)) for i, x in enumerate(row) if x}
        while a:
            j = min(a)
            c = a[j]
            if j not in basis:
                basis[j] = {key: val/c for key, val in a.items()}
                break
            for key, val in basis[j].items():
                a[key] = a.get(key, Q(0))-c*val
                if not a[key]:
                    del a[key]
    return len(basis)


def nullity(fields):
    d = len(fields[0])
    eye = np.eye(d, dtype=complex)
    # Real controls. Complex commutant dimension equals real Hermitian dimension.
    rows = np.vstack([np.kron(eye, a)-np.kron(a.T, eye) for a in fields])
    assert not rows.imag.any() and np.array_equal(rows.real, np.rint(rows.real))
    return d*d-rank_exact(rows.real)


def tests_tags():
    for m in range(1, 51):
        assert sum((comb(m, j)-(comb(m, j-1) if j else 0))**2
                   for j in range(m//2+1)) == catalan(m)
    for n in range(2, 5):
        x, r = profiles(n)
        z = field(n, [1]*n, Z)
        assert nullity([x, r]) == 1
        assert nullity([x, z]) == catalan(n)
        blocks = [j % 2 for j in range(n)]
        assert nullity([x, z, field(n, blocks, Z)]) == (
            catalan(n//2)*catalan(n-n//2))
        assert nullity([x, field(n, [1, -1]+list(range(3, n+1)), Z)]) == 2
    print("Exact: 50 multiplicity sums, 12 commutant dimensions.")
    # Chirality changes the Lie algebra for a three-axis profile.
    for sign, rank in [(1, 3), (-1, 6)]:
        ops = [field(2, (1, sign), p) for p in (X, Y, Z)]
        basis = [site(2, j, p) for j in range(2) for p in (X, Y, Z)]
        ops += [1j*comm(a, b) for a, b in combinations(ops, 2)]
        table = np.array([[np.trace(a @ b) for b in basis] for a in ops])
        assert not table.imag.any() and np.array_equal(table.real, np.rint(table.real))
        assert rank_exact(table.real) == rank
    print("Exact: equal site Gram tables, Lie ranks 3 and 6 for opposite orientations.")


def tests_stability():
    # Pauli support sectors. Columns are commutator images in an orthonormal basis.
    count = 0
    for n in range(1, 6):
        for m in range(1, n+1):
            for active in combinations(range(n), m):
                if n == 5 and m > 3:
                    continue
                basis = np.stack([kron(pauli[x] for x in label)
                                  for label in product((1, 2, 3), repeat=m)])
                local = [field(m, [1]*m, X), field(m, [j+1 for j in active], Z)]
                gram = np.zeros((len(basis), len(basis)))
                for h in local:
                    cols = comm(h, basis).reshape(len(basis), -1)
                    gram += (cols.conj() @ cols.T).real/2**m
                assert np.linalg.eigvalsh(gram).min()>0.4-tol
                count += 1
    print(count, "support sectors above the inverse bound (numerical).")


def tests_swap(rng):
    for n in range(1, 4):
        d = 2**n
        eigen = [np.linalg.eigh(a)[1][:, i] for a in (X, Y, Z) for i in range(2)]
        probes = np.stack([kron(row) for row in product(eigen, repeat=n)])
        for _ in range(6):
            k0 = rng.normal(size=(d, d))+1j*rng.normal(size=(d, d))
            k = 0.1*(k0+k0.conj().T)
            for h in profiles(n):
                t, u = 0.23, 0.11
                a = np.ptp(np.linalg.eigvalsh(k))*t/2
                b = np.ptp(np.linalg.eigvalsh(k+h))*u/2
                assert a+b<np.pi/2
                r, v = time(k, t), time(k+h, u)
                w = (v @ r).conj().T @ (r @ v)
                loss = 1-abs(np.trace(w)/d)**2
                hi = (t*u)**2*norm2(comm(k, h))
                lo = hi*(np.cos(a+b)*np.sinc(a/np.pi)*np.sinc(b/np.pi))**2
                assert lo-tol <= loss <= hi+tol
                sample = np.sum((probes @ w.T)*probes.conj(), axis=1)
                avg = 1-np.mean(abs(sample)**2)
                assert 2*loss/3-tol <= avg <= loss+tol
                theory = 0
                for label in product(range(4), repeat=n):
                    c = np.trace(kron(pauli[j] for j in label) @ w)/d
                    theory += abs(c)**2/3**sum(j != 0 for j in label)
                check(theory, 1-avg)
    print("36 order tests: clock inequalities and local Pauli averages (numerical).")
    swap = np.eye(4)[[0, 2, 1, 3]]
    r = field(2, (1, -1), Z)/2
    v = np.eye(4)[:, 1]
    a = time(swap, np.pi/2)
    b = time(swap+r, np.pi/(2*sqrt(2)))
    check(abs(np.vdot(a @ b @ v, b @ a @ v))**2, 0)
    check(comm(swap, field(2, (1, 1), X)), np.zeros_like(swap))
    print("Exchange: collective control commutes. Relative order overlap zero (numerical).")


def tests_moments(rng):
    # Sphere quadrature by parity and distinct even moments through degree four.
    a, b = Q(1, 15), Q(3, 40)
    assert 6*a+8*b == 1
    assert 2*a+8*b/3 == Q(1, 3)
    assert 2*a+8*b/9 == Q(1, 5) and 8*b/9 == Q(1, 15)
    xyz = [s*r for s in (-1, 1) for r in np.eye(3)]
    xyz += [np.asarray(v)/sqrt(3) for v in product((-1, 1), repeat=3)]
    pts = np.stack(xyz)
    weights = np.array([float(a)]*6+[float(b)]*8)
    k0 = rng.normal(size=(4, 4))+1j*rng.normal(size=(4, 4))
    k = (k0+k0.conj().T)/2
    pair = 0
    for p, q in product((X, Y, Z), repeat=2):
        pair += (np.trace(k @ np.kron(p, q))/4).real**2
    density = [(I+sum(v*M for v, M in zip(row, (X, Y, Z))))/2 for row in pts]
    energy = 0
    for h, ax in zip(profiles(2), (0, 2)):
        bmat = 1j*comm(k, h)
        g = np.empty((len(pts), len(pts)))
        for i, j in product(range(len(pts)), repeat=2):
            rho = np.kron(density[i], density[j])
            g[i, j] = (np.trace(rho @ (h @ bmat+bmat @ h))
                       -2*np.trace(rho @ h)*np.trace(rho @ bmat)).real
        bcoef = np.array([[np.trace(bmat @ np.kron(p, q)).real/4
                           for q in (X, Y, Z)] for p in (X, Y, Z)])
        # Remove the constant and odd parts in one variable, project the other to linear.
        proj1 = 3*pts @ pts.T*weights[None, :]
        proj2 = np.eye(14)-weights[None, :]-proj1
        for j, (part, coeff) in enumerate([(proj2 @ g @ proj1.T, bcoef),
                                            (proj2 @ g.T @ proj1.T, bcoef.T)]):
            strength = (j+1 if ax == 2 else 1)
            theory = 4*strength**2/3*((coeff**2).sum()/15+(coeff[ax]**2).sum()/45)
            measured = weights @ (part**2) @ weights
            check(theory, measured)
            energy += measured
    assert energy >= 16*pair/225-tol
    print("Exact local quadrature moments. Four two-site harmonic energies agree (numerical).")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions.")
    rng = np.random.default_rng(164)
    tests_tags()
    tests_graph(rng)
    tests_stability()
    tests_swap(rng)
    tests_moments(rng)
    print("PASS. All examples are synthetic.")
