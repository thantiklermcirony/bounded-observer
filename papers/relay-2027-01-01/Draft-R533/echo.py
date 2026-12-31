"""Echo.md. Deterministic finite controls. Python 3.11+, NumPy. No observations."""
from itertools import product
from math import exp, sqrt

import numpy as np


X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
I = np.eye(2)


def same(x, y):
    np.testing.assert_allclose(x, y, atol=1e-11, rtol=0)


def branches(A):
    return [(np.eye(len(A))+b*A)/2 for b in (1, -1)]


def law(h, *ports):
    states = [h]
    for A in ports:
        states = [P @ v for v in states for P in branches(A)]
    p = np.sum(np.abs(states)**2, axis=-1).reshape((2,)*len(ports))
    same(p.sum(), 1)
    return p


def bound(e, d):
    k = min(2*d, 1-e)
    return (1+sqrt(e*(1-k))+sqrt(k*(1-e)))/2


def check(h, P, Q, R):
    for T in (P, Q, R):
        same(T, T.conj().T)
        same(T @ T, np.eye(len(h)))
    e = np.linalg.norm((P@Q+Q@P) @ h/2)**2
    same(2*np.trace(law(h, P, Q, P).sum(axis=1))-1, e)
    same(sum(np.linalg.norm(A @ Q @ A @ h)**2 for A in branches(P)), e)
    d = 1-np.trace(law(h, P, R, P).sum(axis=1))
    raw = law(h, P, Q, R)
    success = raw.max(axis=1).sum()
    shift = np.abs(raw.sum(axis=1)-law(h, P, R)).sum()/2
    beta = 1-np.trace(law(h, P, Q, R, Q).sum(axis=(0, 2)))
    assert shift**2 <= beta/2+1e-11
    assert success <= bound(np.clip(e, 0, 1), np.clip(d, 0, .5))+1e-11
    return e, d, success, shift


def angle(e):
    return sqrt(e)*Z+sqrt(1-e)*X


def blocks(A, B):
    return np.block([[A, np.zeros_like(A)], [np.zeros_like(A), B]])


def sharpness():
    for e, k in product(np.arange(17)/16, repeat=2):
        w = max(0, e+k-1)
        if w == 0:
            actual = check(np.array([1., 0.]), Z, angle(e), angle(1-k))
        else:
            T = angle((e-w)/(1-w) if w < 1 else 0)
            h = np.array([sqrt(w), 0, 0, sqrt(1-w)])
            actual = check(h, blocks(Z, Z), blocks(Z, T), blocks(X, T))
        same(actual[:3], [e, k/2, bound(e, k/2)])
    same(check(np.array([1., 0.]), Z, X, Z), [0, 0, .5, .5])
    print("289 parameter pairs attain the bound. Old-record shift example = 1/2.")


def generic():
    rng = np.random.default_rng(533)
    for n in (3, 5, 11):
        def unitary():
            return np.linalg.qr(rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)))[0]
        for _ in range(12):
            ops = []
            for j in range(3):
                U = unitary()[:, :1+(j % (n-1))]
                ops.append(np.eye(n)-2*U@U.conj().T)
            check(unitary()[:, 0], *ops)
    print("36 complex cases passed the identities and both error bounds.")


def pairs():
    h = np.array([1., 0., 0., 1.])/sqrt(2)
    quantum = [np.kron(Z, I), np.kron(X, I), np.kron(I, X)]
    v = np.ones(4)/2
    classical = [np.kron(Z, I), np.kron(I, Z), np.kron(I, Z)]
    for depth in (1, 2):
        for seq in product(range(3), repeat=depth):
            same(law(h, *(quantum[i] for i in seq)), law(v, *(classical[i] for i in seq)))
    same(check(h, *quantum)[:3], [0, 0, .5])
    same(check(v, *classical)[:3], [1, 0, 1])
    print("All 12 short laws coincide. Guessing after P gives 1/2 versus 1.")


def routes(depth):
    n = depth+2
    L = []
    for start in (0, 1):
        perm = np.arange(n)
        for j in range(start, n-1, 2):
            perm[j:j+2] = [j+1, j]
        L.append(np.kron(np.eye(n)[perm], I))
    R = np.eye(2*n)
    R[-2:, -2:] = X
    P, Q = np.kron(np.eye(n), Z), np.kron(np.eye(n), X)
    h = np.eye(2*n)[0]
    U = np.eye(2*n)
    for j in range(n-1):
        same(R @ U @ h, U @ h)
        U = L[j % 2] @ U
    for probe in L+[R]:
        same(check(h, P, Q, probe)[:3], [0, 0, .5])
    same(check(h, P, Q, U.T @ R @ U)[:3], [0, .5, 1])
    print(f"Route of {depth+1} moves. Each generator gives 1/2, composite gives 1.")


if __name__ == "__main__":
    sharpness()
    generic()
    pairs()
    routes(0)
    routes(7)
    N, M = 27795, 39308
    assert .9996**11511 < .01 < .9996**11510
    false_pass = exp(-.02**2/(1/N+2/M))
    assert false_pass < .01
    print(f"Calibration false-pass bounds {(.9996**11511):.10f} and {false_pass:.10f}")
