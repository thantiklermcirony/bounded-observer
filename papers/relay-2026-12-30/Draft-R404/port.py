"""Port.md. Synthetic stress tests and sharp examples. Python 3 with NumPy."""
from math import sqrt, pi, cos, sin, ceil, log, log1p
import numpy as np

rng = np.random.default_rng(40403)
I = np.eye(2)
J = np.array([[0., -1.], [1., 0.]])
U = sqrt(1/3)*I + sqrt(2/3)*J
rays = [np.array([cos(j*pi/3), sin(j*pi/3)]) for j in range(3)]


def adj(a):
    return a.conj().T


def proj(v):
    return np.outer(v, v.conj())


def complex_matrix(n, m):
    return rng.normal(size=(n, m)) + 1j*rng.normal(size=(n, m))


def check(x, y):
    np.testing.assert_allclose(x, y, atol=5e-12, rtol=5e-12)


def mass(a):
    return np.trace(a).real


def random_model(d, e, loss, steps):
    # General complex environment. Flatten the output as A, E, H.
    v = complex_matrix(2*e*d, 2*d)
    V = np.linalg.qr(v)[0]
    if loss:
        V = v / np.linalg.norm(v, 2)
    kraus = V.reshape(2, e, d, 2*d).transpose(1, 0, 2, 3).reshape(e, 2*d, 2*d)
    def advance(x):
        return sum(k @ x @ adj(k) for k in kraus)
    T = (np.kron(U.T, np.eye(e*d)) @ V).reshape(2, e*d, 2, d)
    C = (T[0, :, 0] - T[1, :, 1])/2
    D = (T[1, :, 0] + T[0, :, 1])/2
    F = (T[1, :, 0] - T[0, :, 1])/2
    def fail(x, u):
        return max(0., mass(x @ np.kron(proj(J@u), np.eye(d))))
    phi = rng.uniform(0., 2*pi)
    u = np.array([cos(phi), sin(phi)])
    M = complex_matrix(d, d)
    h = M @ adj(M)
    x = np.kron(proj(u), h / mass(h))
    qp = 0.
    sump = 0.
    for t in range(steps):
        tau = np.trace(x.reshape(2, d, 2, d), axis1=0, axis2=2)
        def norm2(a):
            return mass(a @ tau @ adj(a))
        p = sum(fail(advance(np.kron(proj(z), tau)), U@z) for z in rays)/3
        check(p, norm2(F)+(norm2(C)+norm2(D))/2)
        assert fail(advance(np.kron(proj(u), tau)), U@u) <= 3*p+1e-12
        x = advance(x)
        u = U @ u
        q = fail(x, u)
        sump += p
        assert sqrt(q) <= sqrt(qp)+sqrt(3*p)+1e-10
        assert q <= 3*(t+1)*sump+1e-10
        qp = q


def hidden_examples():
    # A hidden shift applies different attenuation while preserving the visible ray.
    b = np.roll(np.diag([1., 0.2, 0.8]), 1, axis=0)
    V = np.kron(U, b)
    h = np.diag([0.3, 0.5, 0.2])
    for _ in range(6):
        for x in rays:
            out = V @ np.kron(proj(x), h) @ adj(V)
            check(out, np.kron(proj(U@x), b@h@b.T))
        h = b@h@b.T
    assert not np.allclose(b.T@b, np.eye(3))
    # Two input rays can conceal a filter.
    X = np.column_stack(rays[:2])
    L = X @ np.diag([1., np.exp(0.3j)]) @ np.linalg.inv(X)
    W = sqrt(.5)*U@L
    assert np.linalg.norm(W, 2) < 1
    for x in rays[:2]:
        check(proj(W@x), .5*proj(U@x))
    third = abs((J@U@rays[2]) @ W @ rays[2])**2
    assert third > .01
    print(f"Two-ray filter passes both, third discrepancy {third:.8f}.")
    # Finite hidden register, arbitrary launch rank. Compute per-site test rates.
    cases = 0
    for d in range(1, 13):
        for k in range(1, d+1):
            h = np.r_[np.ones(k)/k, np.zeros(d-k)]
            wrong = []
            for t in range(d+1):
                wrong.append(h[-1]*sum(abs((J@U@x) @ U @ J @ x)**2 for x in rays)/3)
                h = np.r_[0., h[:-1]] + np.eye(d)[-1]*h[-1]
            assert np.nonzero(wrong)[0][0] == d-k
            check(wrong[d-k], 1./k)
            cases += 1
    print(f"Hidden shift reaches the exact cutoff for all {cases} dimension/rank pairs.")


def distortion(b, eps):
    # Return wrong weights including lost trials, in a frame co-rotating with U.
    y = np.array([1., 0.])
    p, q = [], [0.]
    for t, bt in enumerate(b):
        M = I+eps*bt*np.array([[0., 1.], [3., 0.]])
        M /= np.linalg.norm(M, 2)
        refs = [np.linalg.matrix_power(U.T, t)@x for x in rays]
        per = sum(abs((J@x) @ (M-I) @ x)**2 for x in refs)/3
        p.append((y@y)*per)
        y = M@y
        q.append(y[1]**2)
    return np.array(p), np.array(q)


def sharp():
    for n in (1, 4, 16, 64):
        p, q = distortion(np.ones(n), 1e-9)
        ratio = q[-1]/p.mean()
        print(f"Window {n:2d}, ratio {ratio:.9f}, bound {3*n*n}.")
        assert .99999 < ratio/(3*n*n) <= 1+1e-10
    for r in (.25, .81):
        root = sqrt(r)
        upper = 3*r/(1-root)**2
        for n in (8, 32, 128):
            # Decreasing epsilon keeps even the largest perturbation small.
            p, q = distortion(root**(-np.arange(n, dtype=float)), 1e-8*root**(n-1))
            weights = (1-r)*r**np.arange(n)
            ratio = (weights@q[:-1]+r**n*q[-1])/(weights@p)
            lower = np.mean((1-root**np.arange(1, n+1))**2)
            assert lower-1e-5 <= ratio/upper <= 1+1e-10
            print(f"Geometric r={r}, length {n:3d}, ratio {ratio:.6f}, bound {upper:.6f}.")


if __name__ == "__main__":
    for d in (1, 2, 3, 7):
        for e in (1, 2, 4):
            for loss in (True, False):
                for _ in range(10):
                    random_model(d, e, loss, 12)
    print("240 complex models, 2880 steps, three-input identity and prediction bounds passed.")
    hidden_examples()
    sharp()
    for c, m in [(48, 14379), (3, 898)]:
        assert ceil(log(.05)/log1p(-.01/c)) == m
        assert c*(1-.05**(1/m)) < .01
    print("Both zero-event sample sizes checked. Synthetic calculations only.")
