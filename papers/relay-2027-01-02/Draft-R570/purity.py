"""R570. Conditional Slater memory checks and deterministic band quadrature.
Run with Python 3.10+ and NumPy. No sampling of equilibrium doors.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
from itertools import product
from math import comb, log
import numpy as np

if not __debug__:
    raise RuntimeError("Run without -O")
rng = np.random.default_rng(57091)
b = 3 / 4
I = np.eye
S = np.array([I(2), [[0, 1j], [1j, 0]], [[0, 1], [-1, 0]], np.diag([1j, -1j])])
# Five unit quaternions at the simplex vertices.
U = np.zeros((5, 4))
for j in range(1, 5):
    U[:j, j-1] = 1
    U[j, j-1] = -j
    U[:, j-1] *= np.sqrt(5 / (4*j*(j+1)))
G = np.einsum('ik,kab->iab', U, S)
A = [0, 1, 4, 5]


def adj(X):
    return X.conj().swapaxes(-1, -2)


def close(a, c, tol=1.e-9):
    assert np.max(np.abs(a-c)) < tol, np.max(np.abs(a-c))


def block(X, a):
    return X[..., a, :][..., :, a]


def transfer(V):
    """V has trailing dimensions (5, r, r), paired one-particle colors."""
    def spin(M):
        X = np.einsum('iab,...ijk->...ajbk', M, V)
        return X.reshape(X.shape[:-4]+(n, n))
    n = 2*V.shape[-1]
    P = spin(np.broadcast_to(I(2), (5, 2, 2)))
    B = np.broadcast_to((5+b)*I(2*n), P.shape[:-2]+(2*n, 2*n)).astype(complex)
    B[..., :n, n:] = -P
    B[..., n:, :n] = -adj(P)
    C = np.zeros_like(B)
    C[..., :n, n:] = spin(G)
    C[..., n:, :n] = -adj(spin(adj(G)))
    X = np.linalg.inv(B)
    T = np.zeros(B.shape[:-2]+(4*n, 4*n), complex)
    T[..., :2*n, :2*n] = X
    T[..., :2*n, 2*n:] = -X @ C
    T[..., 2*n:, :2*n] = -adj(C) @ X
    T[..., 2*n:, 2*n:] = B + adj(C) @ X @ C
    return (T+adj(T))/2


def band(z):
    T = transfer(z[..., None, None])
    e, V = np.linalg.eigh(T)
    assert e[..., 3].max() <= b + 1e-11 and e[..., 4].min() >= 1/b - 1e-11
    W = V[..., 4:]
    C = block(W @ adj(W), A)
    p = np.linalg.eigvalsh(C)
    close(p + p[..., ::-1], 1)
    return p.clip(0, 1)


def ent(p):
    return -p*np.log2(p.clip(1e-150))-(1-p)*np.log2((1-p).clip(1e-150))


def count(p, m, r):
    """Enumerate the exact sector optimum, a physical block and finite bounds."""
    n = len(p)
    assert comb(r, r//2) >= 2**m
    x = np.array(list(product((0, 1), repeat=n)))
    w = np.prod(np.where(x, p, 1-p), axis=1)
    close(w.sum(), 1)
    opt = mode = lower = 0
    for k in range(n+1):
        wk = np.sort(w[x.sum(1) == k])[::-1]
        d = comb(n, k)
        assert len(wk) == d
        cap = d // 2**m
        h = k-r//2
        a = comb(n-r, h) if 0 <= h <= n-r else 0
        assert a <= cap
        opt += wk[:cap].sum()
        mode += wk[:a].sum()
        if a:
            lower += wk[wk >= 1/a].sum()
    upper = min(w[w >= 2.**(m-n-t)].sum()+2.**(-t) for t in range(2*n))
    passive = np.prod(p[-r//2:])*np.prod(1-p[:r//2])
    assert lower <= mode+1e-10 and passive <= mode+1e-10
    assert mode <= opt+1e-10 and opt <= upper+1e-10
    print(f"  {m:2d}  {r:2d}  {lower:.8f}  {passive:.8f}  {mode:.8f}  {opt:.8f}  {min(upper,1):.8f}")
    return opt


def finite():
    q = 2
    a = [i*q*q+j for i in A for j in range(q*q)]
    n = len(a)
    def paired(Y):
        return np.array([np.kron(y, y.conj()) for y in Y])
    def random_unitary():
        M = rng.normal(size=(q, q))+1j*rng.normal(size=(q, q))
        return np.linalg.qr(M)[0]
    def wedge(T, half):
        W = np.linalg.qr(np.linalg.matrix_power(T, half)[:, n:])[0]
        return W @ adj(W)
    z = np.exp(2j*np.pi*rng.random(5))
    Z = np.array([np.diag([t, 1]) for t in z])
    T0 = transfer(paired(Z))
    Q0 = wedge(T0, 2)
    diag = [i*q*q+j*(q+1) for i in A for j in range(q)]
    fixed = np.diag([0]*(2*q)+[1]*(2*q))
    close(block(Q0, diag), fixed)
    R = np.array([random_unitary() for _ in range(5)])
    for delta in (1.e-2, 1.e-3, 1.e-4):
        U = Z.copy()
        U[:4] = (np.cos(delta)*I(2)+1j*np.sin(delta)*(R[:4] @ np.diag([1,-1])
                                                     @ adj(R[:4]))) @ Z[:4]
        Q = wedge(transfer(paired(U)), 2)
        loss = np.abs(np.diag(block(Q, diag)-fixed)).sum()
        assert loss <= 4*q*np.linalg.norm(Q-Q0, 2)**2+1e-10
    Q = wedge(transfer(paired(R)), 2)
    p = np.linalg.eigvalsh(block(Q, a)).clip(0, 1)
    print("Constructed q=2, L=4. Collision-mode loss bound passed.")
    print("   m   r  lower       passive     physical    sector      upper")
    for m, r in [(1, 2), (4, 6), (7, 10), (9, 12), (11, 14)]:
        count(p, m, r)
    for k in range(1, n+1):
        tight = np.sort(p*(1-p))[:k].sum()
        for h in range(k+1):
            best = np.prod(p[n-h:])*np.prod(1-p[:k-h])
            assert best <= np.exp(-tight)+1e-10
        X = rng.normal(size=(n, k))+1j*rng.normal(size=(n, k))
        J = np.linalg.qr(X)[0]
        w = np.linalg.eigvalsh((adj(J)*p) @ J)
        for h in range(k+1):
            assert (np.prod(w[k-h:])*np.prod(1-w[:k-h])
                    <= np.prod(p[n-h:])*np.prod(1-p[:k-h])+1e-10)


def energy():
    # Two identical angle symbols. Enumerate the eight-particle wedge.
    z = np.array([-1., 1, 1, 1, 1])
    T = np.kron(transfer(z[:, None, None]), I(2))
    e, V = np.linalg.eigh(T)
    n = 8
    W = V[:, n:]
    P = W @ adj(W)
    site = [2*i+j for i in A for j in range(2)]
    both = site + [i for i in range(2*n) if i not in site]
    p, R = np.linalg.eigh(block(P, site))
    E = I(2*n, dtype=complex)
    E[np.ix_(site, site)] = R
    E = E[:, both]
    Y = np.array(list(product((0, 1), repeat=n)))
    w = np.prod(np.where(Y, p, 1-p), axis=1)
    perm = np.arange(2**n)
    for k in range(n+1):
        ids = [i for i, y in enumerate(Y) if sum(y) == k]
        perm[sorted(ids, key=lambda i: -w[i])] = sorted(
            ids, key=lambda i: (Y[i, :2] != [1, 0]).any())
    close(np.sort(perm), np.arange(2**n))
    # Wedge minors include all signs. Apply the sector sort only on A.
    mask = np.array(list(product((0, 1), repeat=2*n)), bool)
    good = mask.sum(1) == n
    psi = np.zeros((2**n, 2**n), complex)
    psi.ravel()[good] = np.linalg.det((adj(E) @ W)[np.nonzero(mask[good])[1].reshape(-1,n)])
    psi[perm] = psi.copy()
    close(np.linalg.norm(psi), 1)
    close((np.abs(psi[perm])**2).sum(1), w)
    failure = 1-(np.abs(psi[128:192])**2).sum()
    # The one-body matrix from vectors annihilated in each mode.
    a = np.zeros((2*n, 2**(2*n)), complex)
    for i in range(2*n):
        x = np.flatnonzero(good & mask[:, i])
        signs = (-1)**mask[x, :i].sum(1)
        a[i, x-(1 << (2*n-1-i))] = signs*psi.ravel()[x]
    Gout = E @ a @ adj(a) @ adj(E)
    close(np.trace(Gout), n)
    cost = np.trace((P-Gout) @ (V*np.log(e)) @ adj(V)).real
    bound = 2*(-log(b))*max(0, np.sqrt(np.sort(p*(1-p))[:2].sum())-np.sqrt(2*failure))**2
    assert cost >= bound > 0
    print(f"Two symbols. Failure {failure:.8f}. Layer energy rise {cost:.8f}, bound {bound:.8f}.")


def grid(m):
    phases = np.exp(2j*np.pi*np.arange(m)/m)
    z = np.ones((m**3, 5), complex)
    z[:, 1:4] = list(product(phases, repeat=3))
    rows = []
    for t in phases:
        z[:, 0] = t
        rows.append(band(z))
    p = np.concatenate(rows).ravel()
    close(p.mean(), .5)
    v = np.mean(p*(1-p)*(np.log2(p.clip(1e-150))-np.log2((1-p).clip(1e-150)))**2)
    rate = 1-ent(p).mean()
    delta = np.sort(p*(1-p))
    kappa = delta[:int(rate*len(p))].sum()/len(p)
    print(f"  {m:2d}   {4*delta.mean():.8f}   {rate:.8f}   {v:.8f}   {2*(-log(b))*kappa:.8f}")


if __name__ == "__main__":
    close(band(np.ones((1, 5))), .5)
    finite()
    energy()
    print("Uniform phase grid. Last column at the grid rate with rank rounded down.")
    print("side   gamma        rate         variance     layer bound/mode")
    for m in [6, 10, 16, 20]:
        grid(m)
