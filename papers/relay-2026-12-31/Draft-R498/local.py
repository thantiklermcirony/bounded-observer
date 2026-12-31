"""All multiplicity types of three directed votes, with complex input states."""
from math import comb
import numpy as np

rng = np.random.default_rng(498)
weights = np.sqrt([comb(4, j)/16 for j in range(5)])


def near(a, b):
    assert np.max(np.abs(a-b)) < 5e-12


def Lind(L, c):
    A = L.T@L
    return L@c@L.T - (A@c+c@A)/2


def check(votes):
    d = 2**(max(votes)+1)
    I = np.eye(d)
    H = np.array([[(-1)**((i & j).bit_count()) for j in range(d)]
                  for i in range(d)]) / np.sqrt(d)
    w = np.array([i.bit_count() for i in range(d)])
    u = np.repeat(2*np.arange(5), d) + np.tile(w, 5)
    A = np.kron(weights[:, None], I)
    Z = np.diag((-1)**w)
    P, M = np.zeros_like(I), np.zeros_like(I)
    for i in range(d):
        majority_minus = sum((i >> q) & 1 for q in votes) >= 2
        if (i & 1) != majority_minus:
            (M if majority_minus else P)[i ^ 1, i] = 1
    P, M = H@P@H, H@M@H
    near(Z@P@Z, M)
    B = rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d))
    c = B@B.conj().T
    c /= np.trace(c)
    gen = Lind(P, c)+Lind(M, c)
    joint = np.zeros_like(c)
    for L, b in [((P+M)/np.sqrt(2), 4), ((P-M)/np.sqrt(2), 5)]:
        K = np.where(u == (b+w[:, None]), np.tile(L, (1, 5))/np.repeat(weights, d), 0.)
        near(K@A, L)
        near(K*(u-b-w[:, None]), 0.)
        near(K@A@H[:, 0], 0.)
        z, V = np.linalg.eigh(K.T@K)
        joint += Lind(L, c)
        errors = []
        for s in (0.01, 0.005, 0.0025):
            assert max(z)*s < 1
            F = (V*np.sqrt(1-s*z))@V.T
            near((u[:, None]-u)*F, 0.)
            near(F@F+s*K.T@K, np.eye(5*d))
            out = sum(R@c@R.T for R in (F@A).reshape(5, d, d)) + s*L@c@L.T
            near(np.trace(out), 1.)
            errors.append(np.linalg.norm(out-c-s*Lind(L, c), "nuc"))
        assert all(3.8 < a/b < 4.3 for a, b in zip(errors, errors[1:]))
    near(joint, gen)
    print("votes", votes, "local dimension", d, "parities and generator passed")


for vote in [(1, 1, 1), (1, 1, 2), (1, 2, 3)]:
    check(vote)
print("Six lifted channels tested at three strengths each.")
