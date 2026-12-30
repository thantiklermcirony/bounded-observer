"""Synthetic smoke tests of the finite exchange criterion. NumPy is not an exact PSD oracle."""
from itertools import product, permutations
import numpy as np

tol = 1e-8


def words(alphabet, n):
    return [w for i in range(n+1) for w in product(alphabet, repeat=i)]


def star(w):
    # This example uses only self-reversing letters.
    return w[::-1]


def value(w, A):
    z = np.eye(A[0].shape[0], dtype=complex)
    for i in w:
        z = z@A[i]
    return z


def table(A, weights, length):
    return {w: np.diag(value(w, A))@weights for w in words(range(len(A)), length)}


def gram(W, B):
    return np.array([[W[star(u)+v] for v in B] for u in B])


def exchange(W, B, k):
    """Use an actual cycle sum convention, including noncentral accounts."""
    perms = list(permutations(range(k)))
    n = len(B)
    tuples = list(product(range(n), repeat=k))
    slots = np.array(tuples)
    D = len(tuples)
    out = np.ones((len(perms)*D,)*2, dtype=complex)
    for i, sigma in enumerate(perms):
        inv = [sigma.index(t) for t in range(k)]
        for j, tau in enumerate(perms):
            g = [tau[inv[t]] for t in range(k)]
            block = out[i*D:(i+1)*D, j*D:(j+1)*D]
            todo = set(range(k))
            while todo:
                t = max(todo)
                order = []
                while t in todo:
                    todo.remove(t)
                    order.append(inv[t])
                    t = g[t]
                lookup = np.empty((n,n)*len(order), dtype=complex)
                for idx in np.ndindex(lookup.shape):
                    lookup[idx] = W[sum((star(B[a])+B[b] for a,b in zip(idx[::2],idx[1::2])), ())]
                block *= lookup[tuple(y for t in order for y in
                                      (slots[:, t, None],slots[None, :, t]))]
    assert np.max(abs(out-out.conj().T)) < tol
    return out


def recover(W, alphabet, r):
    """Input W alone, no original model, through at least 4r."""
    B = words(alphabet, r)
    G = gram(W, B)
    assert np.max(abs(G-G.conj().T)) < tol
    assert np.linalg.eigvalsh(G)[0] > -tol
    C = []
    for w in words(alphabet, r-1):
        if np.linalg.matrix_rank(gram(W, C+[w]), tol) > len(C):
            C.append(w)
    R = len(C)
    assert np.linalg.matrix_rank(G,tol) == R
    H = gram(W, C)
    # Generator matrices in the short, generally nonorthogonal basis.
    A = [np.linalg.solve(H, np.array([[W[star(u)+(s,)+v] for v in C] for u in C]))
         for s in alphabet]
    assert all(np.max(abs(H@a-a.conj().T@H)) < tol for a in A)
    def pred(w):
        return (H@value(w,A))[0,0]
    assert max(abs(pred(w)-v) for w,v in W.items()) < tol
    ops = [value(w, A) for w in C]
    for a in A:
        for i, m in enumerate(ops):
            assert np.max(abs(a@m - sum(a[j,i]*b for j,b in enumerate(ops)))) < tol
    X = exchange(W, C, 2)[:R*R,R*R:]
    J = np.linalg.inv(np.linalg.cholesky(H)).conj().T
    F = np.kron(J,J)
    X = F.conj().T@X@F
    sv = np.linalg.svd(X, compute_uv=False)
    weights = 1/sv[sv>tol]
    central = all(abs(W[u+v]-W[v+u]) < tol for u in C for v in C)
    integral = np.max(abs(weights-np.rint(weights))) < tol
    return R, sv.max() < 1+tol, central, integral, pred


def sample():
    # Noncommuting Hermitian generators, unequal complex phases.
    A = [np.array([[0,-1j],[1j,0]]), np.diag([1.,-1.])]
    B = words(range(2),3)
    rng = np.random.default_rng(413)
    for lam, expected in [([1,1],(True,True,True)), ([2,2],(True,True,True)),
                          ([1.5,1.5],(True,True,False)), ([1,2],(True,False,True)),
                          ([0.5,1.5],(False,False,False))]:
        W = table(A, lam, 12)
        R,pair,central,integral,pred = recover(W, range(2),3)
        assert R == 4 and (pair,central,integral) == expected
        P = exchange(W,B,2)
        assert (np.linalg.eigvalsh(P)[0] >= -tol) == pair
        for _ in range(40):
            w = tuple(rng.integers(0,2,63))
            assert abs(pred(w)-np.diag(value(w,A))@lam) < tol
        print(lam, "rank", R, "pair", bool(pair), "central", central,
              "integral", bool(integral))
    # A single self-reversing command, two atoms, r=2, order 3.
    for weights, ok in [([1,2], True), ([1.5,1.5],False), ([2.5,2.5],True)]:
        W = table([np.diag([-1.,1.])], weights, 12)
        Q = exchange(W, words(range(1),2),3)
        assert (np.linalg.eigvalsh(Q)[0] >= -tol) == ok
        # A change at the very last word cannot hide even in the kernel of G_2.
        if ok:
            W[(0,)*12] -= .01
            assert np.linalg.eigvalsh(exchange(W,words(range(1),2),3))[0] < -tol
    print("5 full pair matrices, 200 continuations at length 63, 5 order-three matrices")
    print("Two changes confined to length 12 rejected despite an unchanged short Gram matrix.")


if __name__ == "__main__":
    sample()
