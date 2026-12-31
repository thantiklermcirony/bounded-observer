"""Numerical checks for two local clocks and support of a qubit unitary.

Python 3.11 and NumPy. Run python -B sites.py without optimization.
Coordinates use site 0 as the leftmost tensor factor. No external data.
"""
from itertools import combinations
import numpy as np


I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.]).astype(complex)
R = (I-1j*(X+Y+Z))/2
S = R.conj().T@X
P, Q, K = (X+Z)/np.sqrt(2), Y, (X-Z)/np.sqrt(2)
TOL = 3e-11


def close(x, y):
    np.testing.assert_allclose(x, y, rtol=TOL, atol=TOL)


def hs2(a):
    """Squared Hilbert-Schmidt norm divided by input dimension."""
    return np.vdot(a, a).real/a.shape[1]


def local(a, i, n):
    return np.kron(np.kron(np.eye(1 << i), a), np.eye(1 << (n-1-i)))


def haar(rng, d):
    q, t = np.linalg.qr(rng.normal(size=(d, d))+1j*rng.normal(size=(d, d)))
    diag = np.diag(t)
    return q*(diag/np.abs(diag))


def compressed(g, keep, n):
    """Normalized partial trace on discarded sites and inverse embedding."""
    order = list(keep)+[i for i in range(n) if i not in keep]
    perm = order+[i+n for i in order]
    k, m = 1 << len(keep), 1 << (n-len(keep))
    shape = [2]*(2*n)
    p = g.reshape(shape).transpose(perm).reshape(k, m, k, m)
    small = p.trace(axis1=1, axis2=3)/m

    def lift(a):
        together = np.kron(a, np.eye(m)).reshape(shape)
        return together.transpose(np.argsort(perm)).reshape(g.shape)

    return small, lift


def score(g, i, n):
    d = len(g)
    clocks = [local(c, i, n) for c in (R, S)]
    z = np.array([np.trace(g.conj().T@l@g@l.conj().T)/d for l in clocks])
    close(z.imag, 0)
    assert np.all(z.real >= -0.5-TOL) and np.all(z.real <= 1+TOL)
    s = np.sum(1-np.abs(z)**2)

    axes = [local(c, i, n) for c in (X, Y, Z)]
    proj = (g+sum(l@g@l for l in axes))/4
    keep = [a for a in range(n) if a != i]
    small, lift = compressed(g, keep, n)
    close(lift(small), proj)
    w = hs2(g-proj)
    assert s/6 <= w+TOL and w <= 2*s+TOL

    # Independent coordinate check in the sum, difference and normal axes.
    a, b, c = [compressed(local(l, i, n)@g, keep, n)[0] for l in (P, Q, K)]
    close(w, hs2(a)+hs2(b)+hs2(c))
    midpoint = 1-1.5*w+hs2(a)+hs2(b)/2
    skew = np.sqrt(2)*np.vdot(a, b).real/len(a)
    close(z, [midpoint+skew, midpoint-skew])
    if w > 1e-12:
        # The nonidentity conditional pair has squared sum at most 8/7.
        conditional = (z.real-(1-w))/w
        assert conditional@conditional <= 8/7+TOL
    assert w <= 7*s/6+TOL
    return w, s


def profile(g, n):
    close(g.conj().T@g, np.eye(1 << n))
    return np.array([score(g, i, n) for i in range(n)])


def check_subset(g, keep, n, table):
    a, lift = compressed(g, keep, n)
    u, singular, vh = np.linalg.svd(a)
    nearby = lift(u@vh)
    close(nearby.conj().T@nearby, np.eye(len(g)))
    residual, distance = hs2(g-lift(a)), hs2(g-nearby)
    close(residual, 1-np.mean(singular**2))
    close(distance, 2*(1-np.mean(singular)))
    omitted = [i for i in range(n) if i not in keep]
    w, s = table[omitted, :].sum(axis=0)
    assert residual <= w+TOL and distance <= 2*residual+TOL
    assert distance <= 4*s+TOL and distance <= 7*s/3+TOL
    return distance


def random_checks():
    rng = np.random.default_rng(519)
    rows, subsets = 0, 0
    for n in range(1, 6):
        for _ in range(12):
            g = haar(rng, 1 << n)
            table = profile(g, n)
            rows += n
            for k in range(n+1):
                for keep in combinations(range(n), k):
                    check_subset(g, keep, n, table)
                    subsets += 1
    print(f"60 seeded unitaries, 1-5 qubits, {rows} site tests and {subsets} subset tests passed")


def endpoints():
    for clock in (R, S):
        close(clock.conj().T@clock, I)
        close(abs(np.trace(np.linalg.matrix_power(clock, 3))), 2)
    close(R@S, X)
    # Saturates the improved upper bound and its polar version on the empty set.
    g = np.sqrt(4/7)*P+np.sqrt(3/7)*Q
    tab = profile(g, 1)
    close(tab, [[1, 6/7]])
    distance = check_subset(g, (), 1, tab)
    close(distance, 2)
    print(f"Pauli extremum  w/s={tab[0,0]/tab[0,1]:.9f}  polar_distance_squared/s={distance/tab[0,1]:.9f}")
    for angle in (0.1, 0.01, 0.001):
        g = np.cos(angle)*I+1j*np.sin(angle)*K
        w, s = profile(g, 1)[0]
        close(w, np.sin(angle)**2)
        close(s, 6*w-4.5*w*w)
    print(f"small normal-axis rotation  angle={angle:g}  s/w={s/w:.9f}")


def exchange(i, j, n):
    return np.eye(1 << n).reshape([2]*(2*n)).swapaxes(i, j).reshape(1 << n, 1 << n)


def chain():
    n = 5
    a, b, c = [exchange(i, i+1, n) for i in range(3)]
    close(a@c, c@a)
    assert hs2(a@b-b@a) > 1
    links = [profile(g, n) for g in (a, b, c)]
    for i, tab in enumerate(links):
        assert np.flatnonzero(tab[:, 1] > TOL).tolist() == [i, i+1]
    g = c@b@a
    for i, target in enumerate([3, 0, 1, 2, 4]):
        for l in (R, S):
            close(g@local(l, i, n)@g.conj().T, local(l, target, n))
    tab = profile(g, n)
    close(tab, [[3/4, 15/8]]*4+[[0, 0]])
    close(check_subset(g, (0, 1, 2, 3), n, tab), 0)
    # Commutation alone cannot reconstruct disjointness. Adjacent CZ gates commute.
    cz = np.diag([1, 1, 1, -1])
    h, k = np.kron(cz, np.eye(8)), np.kron(np.eye(2), np.kron(cz, np.eye(4)))
    close(h@k, k@h)
    assert score(h, 1, n)[1] > TOL and score(k, 1, n)[1] > TOL
    print("SWAP chain  active sites 0,1,2,3  w=3/4  s=15/8  idle site 4")
    print("disjoint swaps commute, neighboring swaps do not, overlapping CZ gates commute")


def rare_phase():
    print("all-zero phase flip  n  sum_s         HS_distance_squared   witness_trace_distance")
    for n in (2, 4, 6, 8):
        d = 1 << n
        g = np.eye(d)
        g[0, 0] = -1
        # Permutation symmetry makes all sites equivalent. Test both endpoints.
        w, s = score(g, 0, n)
        close([w, s], score(g, n-1, n))
        close([w, s], [2/d, 8*(d-1)/d**2])
        distance = check_subset(g, (), n, np.tile([w, s], (n, 1)))
        close(distance, 4/d)
        psi = (np.eye(d)[0]+np.eye(d)[1])/np.sqrt(2)
        witness = np.sqrt(1-abs(np.vdot(psi, g@psi))**2)
        close(witness, 1)
        print(f"                    {n:2d}  {n*s:.9f}   {distance:.9f}           {witness:.1f}")


if __name__ == "__main__":
    endpoints()
    random_checks()
    chain()
    rare_phase()
