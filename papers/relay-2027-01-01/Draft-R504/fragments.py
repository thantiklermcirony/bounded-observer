"""Synthetic real-matrix checks for Fragments.md. Run with assertions enabled."""
from itertools import product
from functools import reduce
import numpy as np

rng = np.random.default_rng(50437)
I = np.eye(2)
X = I[::-1]
Z = np.diag([1., -1.])
R = X @ Z
W = np.kron(R, R)
tol = 2e-10


def tensor(*items):
    return reduce(np.kron, items, np.array(1.))


def check(a, b):
    np.testing.assert_allclose(a, b, atol=tol, rtol=0.)


def norm1(a):
    return np.linalg.svd(a, compute_uv=False).sum()


def sign(a):
    vals, vecs = np.linalg.eigh(a)
    return (vecs * np.where(vals < 0, -1., 1.)) @ vecs.T


def average_transpose(a, dims, site):
    g = a.reshape(dims + dims).swapaxes(site, site + len(dims))
    return (a + g.reshape(a.shape)) / 2


def regroup(a, dims, order):
    axes = order + [i + len(dims) for i in order]
    return a.reshape(dims + dims).transpose(axes).reshape(a.shape)


def random_density(n):
    g = rng.normal(size=(n, n))
    return g @ g.T / np.sum(g*g)


def detached(omega, n):
    # Physical order target A,B, reference A,B, then helper C.
    s = rng.uniform()
    d = regroup(tensor(s*W/2, omega), [2, 2, 2, 2, n], [0, 2, 1, 3, 4])
    a = average_transpose(d, [4, 4, n], 0)
    ab = average_transpose(a, [4, 4, n], 1)
    t = np.einsum("ab,aibj->ij", W, omega.reshape(4, n, 4, n))
    check(ab, s*tensor(W, W, t)/8)
    check(norm1(ab)/2, s*norm1(t))
    h = sign(t)
    check(np.sum(d*tensor(W, W, h))/2, s*norm1(t))
    x = np.sum(omega*tensor(X, X, h))
    z = np.sum(omega*tensor(Z, Z, np.eye(n)))
    assert abs(norm1(t)-x) <= 1-z+tol
    ea, eb, ec = [random_density(k) for k in (4, 4, n)]
    leaf = tensor(ea, eb, ec)
    m = np.trace(ea)*np.trace(eb)*ec/16
    check(np.sum(d*leaf), np.sum(ab*leaf))
    assert abs(np.sum(d*leaf)) <= 2*s*abs(np.sum(t*m))+tol
    return np.max(abs(a-ab)) > 1e-9


def lift(k):
    zero = np.zeros_like(k)
    return np.block([[zero, -k], [k.T, zero]])


def matching(g, h):
    # g,h are subnormalized amplitudes on C x F for 00,11.
    n = len(g)
    zero = np.zeros_like(g)
    branch = np.vstack([g, zero, zero, h])
    omega = branch @ branch.T
    check(np.trace(omega), 1.)
    k = g @ h.T
    detached_value = norm1(k+k.T)
    integrated = 2*norm1(k)
    overlap = 2*np.linalg.norm(g, axis=0) @ np.linalg.norm(h, axis=0)
    assert detached_value <= integrated+tol and integrated <= overlap+tol
    u, _, vt = np.linalg.svd(k)
    q = lift(u @ vt)
    check(q @ q, -np.eye(2*n))
    # Integrate C into A. Compare the projected difference, achieved
    # bias and calibration using ordinary local symmetric observables.
    d = regroup(tensor(W/2, omega), [2, 2, 2, 2, n], [0, 2, 4, 1, 3])
    visible = average_transpose(d, [4*n, 4], 1)
    check(visible, tensor(R, lift(k), W)/4)
    check(norm1(visible)/2, integrated)
    check(np.sum(d*tensor(R, q, W))/2, integrated)
    observable = q @ tensor(Z, np.eye(n))
    check(observable, observable.T)
    acb = regroup(omega, [2, 2, n], [0, 2, 1])
    check(np.sum(acb*tensor(observable, X)), integrated)
    return k


def split(v, mask):
    indices = sorted(range(len(mask)), key=lambda j: not mask[j])
    return v.reshape([2]*len(mask)).transpose(indices).reshape(2**sum(mask), -1)


def biases(a, b, n):
    out = []
    for i in range(n):
        mask = [j == i for j in range(n)]
        g, h = split(a, mask), split(b, mask)
        out.append(norm1(g @ g.T - h @ h.T))
    return np.array(out)


def records(delta, c):
    n = len(c)
    lam = np.sqrt(1-delta**2)
    d = np.sqrt(1-(lam*c)**2)
    p, q = (1+delta)/2, (1-delta)/2
    bits = [np.array([x, np.sqrt(1-x*x)]) for x in c]
    v, w = tensor(*([I[0]]*n)), tensor(*bits)
    a, b = np.sqrt(p)*v, np.sqrt(q)*w
    check(biases(a, b, n), d)
    erasers = [np.array([[u, r], [r, -u]]) for u, r in bits]
    for mask in product([False, True], repeat=n):
        k = split(a, mask) @ split(b, mask).T
        m = tensor(*(e for e, yes in zip(erasers, mask) if yes))
        value = lam*np.prod(c[np.logical_not(mask)])
        check(norm1(k+k.T), value)
        check(2*np.sum(k*m), value)
        check(2*norm1(k), value)

    # Same individual biases on a different, shared-noise source.
    big = max(d)
    if big > abs(delta)+1e-13:
        r = np.sqrt(np.maximum(0., (big**2-d*d)/(big**2-delta**2)))
        chi = tensor(*(np.array([x, np.sqrt(max(0., 1-x*x))]) for x in r))
        check(v @ chi, 0.)
        ell = np.array([1., -1.])
        weights = (1+ell*delta/big)/2
        a, b = [np.sqrt(weights*(1+sgn*ell*big)/2) @ np.stack([v, chi])
                for sgn in (1, -1)]
    check(biases(a, b, n), d)
    check(2*(a @ b), np.sqrt(1-big**2))
    return 2**n


def erase(a, b):
    # Adaptive separate erasure of two possibly entangled unit branches.
    if a.size == 1:
        return abs(float(a.item()*b.item()))
    g, h = a.reshape(2, -1), b.reshape(2, -1)
    _, u = np.linalg.eigh(g @ g.T - h @ h.T)
    basis = (X+Z) @ u.T / np.sqrt(2)
    ga, hb = basis @ g, basis @ h
    check((ga*ga).sum(axis=1), (hb*hb).sum(axis=1))
    return sum(erase(f, j) for f, j in zip(ga, hb))


def main():
    failure = 0
    for n in (2, 3, 4):
        for _ in range(20):
            failure += detached(random_density(4*n), n)
            g = rng.normal(size=(2, n, 7))
            matching(*(g/np.linalg.norm(g)))
    assert failure > 0
    print("60 mixed sources and 60 matching sources passed.")
    print(f"Using only A's transpose left extra terms in {failure}/60 mixed sources.")
    count = 0
    for n in range(1, 7):
        for delta in (0., .37, -.61, 1.):
            for c in (np.zeros(n), np.ones(n), rng.uniform(size=n), np.full(n, .6)):
                count += records(delta, c)
        for _ in range(10):
            v = rng.normal(size=(2, 2**n))
            check(erase(*(v/np.linalg.norm(v, axis=1, keepdims=True))), 1.)
    print(f"{count} product-source coalitions, 96 shared-noise cases and 60 adaptive erasures passed.")
    u = (3*W+4*tensor(R, I))/5
    check(u @ u.T, np.eye(4))
    a, b = np.eye(4)/np.sqrt(8), u.T/np.sqrt(8)
    check(a.T @ a, b.T @ b)
    check(a @ a.T, b @ b.T)
    k = matching(a, b)
    check(k, u/8)
    separate = max(abs(np.sum((k+k.T)*tensor(x, y)))
                   for x, y in product([I, X, Z], repeat=2))
    values = np.array([separate, norm1(k+k.T), 2*norm1(k)])
    check(values, [0., .6, 1.])
    print("One source, unit target. Success for separate helpers, joint helper, C at A")
    print(" ".join(f"{p:.2%}" for p in (1+values)/2))
    print("90% individual guesses, unit target. Maximum success with records out of reach")
    print("Count   Independent   Unrestricted")
    for n in (1, 2, 4, 8, 16):
        print(f"{n:5d}   {(1+.6**n)/2:11.6%}   {.8:12.6%}")
    print("Synthetic checks only.")


if __name__ == "__main__":
    main()
