"""Deterministic controls for Swap.md. Run with Python 3.10+ and NumPy.
Synthetic matrix tests only. No external inputs or file writes.
"""
import numpy as np

TOL = 1e-10


def same(a, b):
    np.testing.assert_allclose(a, b, atol=TOL, rtol=0)


def check_swap(rho):
    d = len(rho)
    # Direct expectation on rho tensor rho in the product basis.
    ix = np.arange(d*d).reshape(d, d).T.ravel()
    tr = np.kron(rho, rho)[ix, np.arange(d*d)].sum()
    same(tr, np.trace(rho @ rho))
    return (1-tr.real)/2


def check(A, n, r, check_proof=True):
    """A is a row of n+1 state factors of width r, with good block first.
    Group verifier rows by active outcome index, allowing arbitrary row ranks.
    Rectangular factors instead of square roots give the identical Gram proof.
    """
    rows = len(A)//n
    assert A.shape == (n*rows, (n+1)*r)
    probs = (abs(A.reshape(n, rows, n+1, r))**2).sum(axis=(1, 3))
    same(probs.sum(axis=1), 1/n)
    same(np.diag(probs[:, 1:]), 0)
    p = probs[:, 1:].sum()
    rho = A @ A.conj().T
    lam = np.linalg.eigvalsh(rho)[-1]
    impurity = 1-np.trace(rho @ rho).real
    assert lam <= 1-p/n + TOL
    assert impurity >= 2*p*(1-p/n)/n - TOL
    assert impurity >= 2*(n-1)*p/n**2 - TOL
    if impurity < 0.5:
        # The inverse has infinite slope at I=1/2. Push the numerical
        # tolerance through the square root before testing the bound.
        assert p <= n*(1-np.sqrt(max(0, 1-2*(impurity+TOL))))/2 + TOL
    if len(rho) <= 10:
        same(check_swap(rho), impurity/2)
    if check_proof:
        gram = A.conj().T @ A
        vals, vecs = np.linalg.eigh(gram)
        same(vals[-1], lam)
        z = vecs[:, -1]
        q_i = (np.abs(z.reshape(n+1, r)[1:])**2).sum(axis=1)
        q = q_i.sum()
        T = np.outer(z, z.conj())
        T[r:, r:] += np.eye(n*r)/n
        same(np.trace(A @ T @ A.conj().T), lam + p/n)
        norms = []
        for i in range(n):
            keep = np.arange(len(T))//r != i+1
            restricted = T[keep, :][:, keep]
            norm = np.linalg.eigvalsh(restricted)[-1]
            s = 1-q_i[i]+1/n
            same(norm, (s+np.sqrt(max(0, s*s-4*(1-q)/n)))/2)
            norms.append(norm)
        assert lam+p/n <= np.mean(norms)+TOL
        assert np.mean(norms) <= 1+TOL
    return p, lam, impurity


def symmetric(n, p):
    A = np.zeros((n, n+1))
    A[:, 0] = np.sqrt((1-p)/n)
    A[:, 1:] = (1-np.eye(n))*np.sqrt(p/(n*(n-1)))
    actual, lam, impurity = check(A, n, 1, n <= 8)
    same(actual, p)
    same(lam, 1-p/n)
    same(impurity, 2*p/n-p*p/(n*(n-1)))


def star(k, word):
    s = 1 - 2*((word >> np.arange(k)) & 1)
    state = np.r_[1, s/np.sqrt(k)]/np.sqrt(2)
    rows = np.empty((2*k, k+1))
    rows[:, 0] = 1/np.sqrt(2*k)
    rows[:, 1:] = np.vstack((np.eye(k), -np.eye(k)))/np.sqrt(2)
    same(rows.T @ rows, np.eye(k+1))
    return state, rows


def disjoint(n, u):
    # Explicit direct sum on n+2 dimensions. Check correct signs and uniform
    # sampling, including the possibility of opposite signs in other words.
    d = n+2
    first, left = star(n-1, u)
    last, right = star(1, u >> (n-1))
    W = np.zeros((2*n, d))
    W[np.r_[0:n-1, n:2*n-1], :n] = left
    W[[n-1, 2*n-1], n:] = right
    same(W.T @ W, np.eye(d))
    # First branch assigned to missing bit n. Last branch misses bit 1.
    A = np.zeros((d, n+1))
    A[:n, n] = np.sqrt((n-1)/n)*first
    A[n:, 1] = last/np.sqrt(n)
    rho = A @ A.T
    same(1-np.trace(rho @ rho), 2*(n-1)/n**2)
    if d <= 10:
        same(check_swap(rho), (n-1)/n**2)
    output = W @ A
    bits = (u >> np.arange(n)) & 1
    same(output[np.arange(n)+n*(1-bits)], 0)
    for branch, flip in ((n, 1 << (n-1)), (1, (1 << (n-1))-1)):
        x = u ^ flip
        assert x != u
        answers = (x >> np.arange(n)) & 1
        same(output[np.arange(n)+n*(1-answers), branch], 0)
    actual, lam, impurity = check(output.reshape(2, n, -1).transpose(1, 0, 2)
                                  .reshape(2*n, n+1), n, 1, n <= 8)
    same([actual, lam, impurity], [1, (n-1)/n, 2*(n-1)/n**2])


def random_trial(n, rng):
    # Each active outcome projects onto two rows. Each subnormalised state
    # factor has three complex columns. No orthogonality between states.
    r = 3
    shape = (n, 2, n+1, r)
    A = rng.standard_normal(shape) + 1j*rng.standard_normal(shape)
    A[np.arange(n), :, 1+np.arange(n), :] = 0
    A[:, :, 0] *= 10**rng.uniform(-2, 2)
    A /= np.sqrt(n*(np.abs(A)**2).sum(axis=(1, 2, 3), keepdims=True))
    check(A.reshape(2*n, -1), n, r)


if __name__ == "__main__":
    rng = np.random.default_rng(532)
    for n in (2, 3, 4, 5, 8, 16, 32):
        for p in np.linspace(0, 1, 21):
            symmetric(n, p)
        for u in (range(2**n) if n <= 5 else (0, 1, 2**n-1, (2**n-1)//3)):
            disjoint(n, u)
        print(f"n={n:2d}  spectral bound attained on grid; "
              f"sharp linear coefficient {2*(n-1)/n**2:.9f}")
    for n in range(2, 10):
        for _ in range(25):
            random_trial(n, rng)
    # Symmetric correlated replicas with maximally mixed marginals.
    for d in (2, 4):
        copies = np.diag(np.eye(d).ravel()/d)
        swap = np.eye(d*d).reshape(d, d, d, d).transpose(1, 0, 2, 3).reshape(d*d, d*d)
        same(np.trace(copies @ swap), 1)
        reduced = np.trace(copies.reshape(d, d, d, d), axis1=1, axis2=3)
        same(reduced, np.eye(d)/d)
        same(np.trace(reduced @ reduced), 1/d)
    print("Independent and correlated swap controls and 200 complex ensembles passed.")
