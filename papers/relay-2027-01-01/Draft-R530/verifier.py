"""Numerical checks of a compressed parity verifier and a noisy rank bound."""
import numpy as np


def same(a, b):
    np.testing.assert_allclose(a, b, rtol=0, atol=2e-12)


def rank_check(prob, signs):
    # prob[u,v,0] and prob[u,v,1] are the joint probabilities of v and +/-.
    assert prob.min() >= -1e-14
    p = prob.sum(axis=2)
    same(p.sum(axis=1), 1)
    c = prob[:, :, 0] - prob[:, :, 1]
    rank = np.linalg.matrix_rank(c, tol=1e-10)
    kappa = np.sum(p**2)  # Sum over u and v, without averaging the rows.
    bias = np.mean(np.sum(signs*c, axis=1))
    assert rank*kappa + 2e-12 >= len(p)*bias**2
    return rank, kappa, bias


def check(k):
    m = 2**k
    n = m*m
    d = 2*m-1
    h = np.array([[(-1)**((i & a).bit_count()) for a in range(m)]
                  for i in range(m)], dtype=float)
    i, j = np.divmod(np.arange(n), m)
    signs = np.kron(h, h)
    states = np.column_stack((h[i], h[j])) / np.sqrt(2*m)

    # Isometric inclusion. The two entries at label zero coincide.
    eye = np.eye(2*m)
    left, right = eye[:m], eye[m:]
    inc = np.vstack(((left[0]+right[0])/np.sqrt(2), left[1:], right[1:])).T
    same(inc.T @ inc, np.eye(d))
    compressed = states @ inc
    same(compressed @ inc.T, states)
    same(np.sum(compressed**2, axis=1), 1)
    rho = compressed.T @ compressed / n
    assert np.linalg.matrix_rank(rho, tol=1e-10) == d
    same(np.linalg.eigvalsh(rho), [1/(2*m)]*(d-1) + [1/m])

    # Rows are effect vectors ordered by v=(a,b), then by the sign.
    rows = np.stack((left[i]+right[j], left[i]-right[j]), axis=1)
    rows = rows.reshape(2*n, 2*m) / np.sqrt(2*m)
    same(rows.T @ rows, eye)
    reduced = rows @ inc
    same(reduced.T @ reduced, np.eye(d))
    same(reduced[1], 0)  # The negative effect at (0,0) vanishes.
    prob = ((compressed @ reduced.T)**2).reshape(n, n, 2)
    same(prob[:, :, 0], (1+signs)/(2*n))
    same(prob[:, :, 1], (1-signs)/(2*n))
    same(rank_check(prob, signs), (n, 1, 1))

    # Forget the lowest input bit, then flip the reported sign one time in eight.
    mixed = (prob + prob[np.arange(n) ^ 1])/2
    noisy = (7*mixed + mixed[:, :, ::-1])/8
    r, kap, bias = rank_check(noisy, signs)
    same((r, kap, bias), (n//2, 1, 3/8))
    # With probability 1/4 substitute mask zero and a fair sign.
    skew = 0.75*noisy
    skew[:, 0, :] += 1/8
    same(rank_check(skew, signs), (r, 1+(n-1)/16, 9/32))
    print(f"n={2*k} N={n} state_rank={d} ideal_rank={n} "
          f"noisy_rank={r} kappa={kap:.8f} bias={bias:.3f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    for half in (1, 2, 3, 4):
        check(half)
