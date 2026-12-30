"""R439 Haar.md checks. Python 3.11.9, NumPy 2.3.3, no external data.
Use python -B haar.py. A finite average is checked against every projector
second moment before use. Separate seeded Haar samples are a diagnostic.
No numerical test of the full concentration theorem is claimed.
"""
from itertools import permutations
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np


def adj(A):
    return A.conj().swapaxes(-1, -2)


def norm2(A):
    return (abs(A)**2).sum(axis=(-1, -2))


def check(A, B):
    np.testing.assert_allclose(A, B, atol=2e-11, rtol=2e-11)


rng = np.random.default_rng(439)
d, m = 2, 5
S = np.array([np.eye(2), [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], np.diag([1, -1])])
p = np.array([.16, .43, .19, .22])
parts = np.eye(4)[[0, 1, 1, 2, 3]].T
u = parts.mean(axis=1)
gamma = m*(np.diag(u)-np.outer(u, u))/(m*m-1)


def haar(n, count):
    shape = (count, n, n)
    Q, R = np.linalg.qr(rng.normal(size=shape)+1j*rng.normal(size=shape))
    diag = np.diagonal(R, axis1=-2, axis2=-1)
    return Q*(diag/abs(diag))[:, None, :]


def projectors(V):
    return np.einsum("xab,ib,xcb->xiac", V, parts, V.conj())


def finite_average():
    # Six bases with every permutation of their columns. Sufficiency is
    # checked directly, without assuming any general design theorem.
    j, k = np.indices((m, m))
    bases = [np.eye(m)] + [np.exp(2j*np.pi*(a*j*j+j*k)/m)/np.sqrt(m)
                           for a in range(m)]
    V = np.stack([B[:, order] for B in bases for order in permutations(range(m))])
    check(adj(V)@V, np.broadcast_to(np.eye(m), V.shape))
    P = projectors(V)
    swap = np.eye(m*m).reshape(m, m, m, m).swapaxes(0, 1).reshape(m*m, m*m)
    for a in range(4):
        check(P[:, a].mean(axis=0), u[a]*np.eye(m))
        for b in range(4):
            product = np.einsum("xij,xkl->ikjl", P[:, a], P[:, b]).reshape(m*m, m*m)
            check(product/len(V), u[a]*u[b]*np.eye(m*m)+gamma[a, b]*(swap-np.eye(m*m)/m))
    print(len(V), "basis choices reproduce all 16 projector second moments.")
    return V


def verify(name, r, X, design):
    assert np.linalg.eigvalsh(X)[-1] <= 1/r+1e-12 and np.trace(X).real <= 1+1e-12
    blocks = X.reshape(d, m, d, m)
    Z, rho = np.trace(blocks, axis1=1, axis2=3), np.trace(blocks, axis1=0, axis2=2)
    cap = np.linalg.eigvalsh(rho)[-1]
    A = np.einsum("ika,jkb,asbt->ijst", S, S.conj(), blocks)
    check(A, adj(A.swapaxes(0, 1)))
    assert np.max(norm2(A)) <= norm2(rho)+1e-12
    expected_t = np.diag(gamma)*(norm2(X)-norm2(Z)/m)
    expected_p = (np.outer(u, u)*norm2(A)
                  + gamma*(abs(np.trace(A, axis1=2, axis2=3))**2-norm2(A)/m)).sum()
    expected = np.append(expected_t, expected_p)
    assert max(expected_t) <= m/(4*r*(m*m-1)) and expected_p <= norm2(rho)+3/m
    ideal = np.einsum("i,iab->ab", p, S@Z@adj(S))

    def evaluate(V):
        P = projectors(V)
        W = np.einsum("xist,iab->xasbt", P, S).reshape(len(V), d*m, d*m)
        out = (W@X@adj(W)).reshape(len(V), d, m, d, m)
        lab = np.trace(out, axis1=2, axis2=4)
        private = np.trace(out, axis1=1, axis2=3)
        terms = np.einsum("xits,asbt->xiab", P, blocks)
        check(lab, (S@terms@adj(S)).sum(axis=1))
        check(private, sum(P[:, i]@A[i, j]@P[:, j] for i in range(4) for j in range(4)))
        assert np.linalg.eigvalsh(private).max() <= 4*cap+1e-11
        t = norm2(terms-u[:, None, None]*Z)
        purity = norm2(private)
        error = abs(np.linalg.eigvalsh(lab-ideal)).sum(axis=1)/2
        dist = np.sqrt(norm2(V[::2]-V[1::2]))
        assert np.all(abs(error[::2]-error[1::2]) <= min(2, 8*np.sqrt(cap))*dist+1e-11)
        assert np.all(abs(purity[::2]-purity[1::2]) <= 128*cap**1.5*dist+1e-11)
        return np.column_stack((t, purity)), error.mean()

    exact, error = evaluate(design)
    check(exact.mean(axis=0), expected)
    assert error <= np.sqrt(d*m/(r*(m*m-1)))+2/m <= 4*np.sqrt(d/(m*r))
    draws = np.vstack([evaluate(haar(m, 500))[0] for _ in range(7)])
    sigma = draws.std(axis=0, ddof=1)/np.sqrt(len(draws))
    # Check zero-variance cases absolutely instead of dividing by roundoff.
    residual = abs(draws.mean(axis=0)-expected)
    noisy = sigma > 1e-12
    assert np.all(residual[~noisy] < 1e-11)
    score = max(residual[noisy]/sigma[noisy], default=0.)
    assert score < 5
    print(f"{name:17} {r:1}  {cap:.6f}   {expected_p:.6f}   {error:.6f}   {score:.3f}")


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    design = finite_average()
    print("Lab d=2, private m=5. Largest marginal eigenvalue, expected output")
    print("purity, finite-average distance and maximum sampling error in SE.")
    print("Distance uses the 720 choices. SE excludes constant moments.")
    print("case              r  max eig    purity     distance   max SE")
    for r in (1, 3, m):
        C = haar(d*m, 1)[0, :, :r]
        verify("rotated", r, C@adj(C)/r, design)
    verify("flat private", m, np.kron(np.diag([1., 0.]), np.eye(m)/m), design)
    C = haar(d*m, 1)[0, :, :m]
    X = C@adj(C)/m
    # Deliberately cut through the private spectrum to exercise the
    # comparison trajectory even at this small size.
    vals, V = np.linalg.eigh(np.trace(X.reshape(d, m, d, m), axis1=0, axis2=2))
    assert vals[-1] > 1/m and vals[-1] > vals[-2]
    Q = np.kron(np.eye(d), V[:, :-1]@adj(V[:, :-1]))
    cut = Q@X@Q
    lost = np.trace(X-cut).real
    check(lost, vals[-1])
    assert abs(np.linalg.eigvalsh(X-cut)).sum()/2 <= np.sqrt(lost)
    assert lost <= (vals@vals)/vals[-1]
    verify("after cut", m, cut, design)
    print("Five finite averages checked. 17500 seeded Haar draws total.")
    print("Moment, mean, marginal, paired Lipschitz and cut checks passed.")


if __name__ == "__main__":
    main()
