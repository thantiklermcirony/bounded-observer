"""R302. Exact formulas and small dense replays for History.md."""

from fractions import Fraction as F
from itertools import permutations
import numpy as np


def close(x, y):
    assert np.max(np.abs(np.asarray(x)-np.asarray(y))) < 5e-12


def distance_delta(delta):
    close(delta, delta.conj().T)
    return np.sum(abs(np.linalg.eigvalsh(delta)))/2


def tree():
    # Binary paths 0, 10, 11. A fair local split is not a uniform leaf draw.
    p = [F(1, 2), F(1, 4), F(1, 4)]
    assert sum(abs(v-F(1, 3)) for v in p)/2 == F(1, 6)
    # Exhaust all placements of the padded list in a 3 by 2 room.
    D, r = 3, 2
    spectrum = p+[F(0)]*3
    formula = max(sum(spectrum[:k*r])-F(k, D) for k in range(D+1))
    worst = max(sum(abs(sum(x[j:j+r])-F(1, D))
                    for j in range(0, D*r, r))/2 for x in permutations(spectrum))
    assert worst == formula == F(5, 12)
    print("Three leaves   local fair split bias 1/6   worst 3 by 2 embedding", worst)


def shifts(d, r):
    """Orthogonal history images as an isometry into body times lost light."""
    assert d <= r <= d*d
    a, b = divmod(r, d)
    seed = np.arange(d)
    ops = []
    probs = []
    for j in range(d):
        count = a+int(j < b)
        for l in range(count):
            U = np.zeros((d, d), complex)
            U[(seed+j) % d, seed] = np.exp(2j*np.pi*l*seed/d)
            ops.append(U)
            probs.append(1/(d*count))
    V = np.stack(ops, axis=1)*np.sqrt(probs)[None, :, None]
    return V, np.array(probs)


def body(V, state):
    return np.einsum("bea,ac,fec->bf", V, state, V.conj(), optimize=True)


def small_tests():
    rng = np.random.default_rng(302)
    count = 0
    for d in range(2, 7):
        target = np.eye(d)/d
        for r in range(d, d*d+1):
            V, probs = shifts(d, r)
            W = V.reshape(d*r, d)
            close(W.conj().T @ W, np.eye(d))
            for j in range(d):
                col = V[:, :, j]
                close(col @ col.conj().T, target)
            # Maximally entangled input. The reference is untouched.
            M = V.transpose(0, 2, 1).reshape(d*d, r)/np.sqrt(d)
            joint = M @ M.conj().T
            close(np.linalg.eigvalsh(joint), np.sort(np.r_[probs, np.zeros(d*d-r)]))
            predicted = 1-r/(d*d)
            close(distance_delta(joint-np.eye(d*d)/(d*d)), predicted)
            # Independent input on the history and a reference.
            psi = rng.normal(size=(d, d))+1j*rng.normal(size=(d, d))
            psi /= np.linalg.norm(psi)
            M = np.einsum("bea,ac->bce", V, psi).reshape(d*d, r)
            ref = psi.T @ psi.conj()
            actual = distance_delta(M @ M.conj().T-np.kron(target, ref))
            assert actual <= predicted+1e-11
            if r % d == 0:
                t = r//d
                out = body(V, np.ones((d, d))/d)
                close(distance_delta(out-target), predicted)
                close(np.linalg.eigvalsh(out), np.r_[np.zeros(d-t), np.ones(t)/t])
            count += 1
    print("Small dimensions   isometries, all classical leaves and reference tests", count)


def large_tests():
    D, S, m = 252, 1012, 10
    c = F(D, S)
    prob = F(m, S)
    needed = (D+m-1)//m
    assert needed == 26 and m*(needed-1) < D <= m*needed
    # Two disjoint families of product basis vectors. Matrix rows with
    # label below m belong to the tested component, the rest to its kernel.
    rows = np.arange(D)
    bright = np.c_[rows//needed, rows % needed]
    dark = np.c_[m+rows//needed, rows % needed]
    assert len(np.unique(np.vstack([bright, dark]), axis=0)) == 2*D
    assert bright[:, 0].max() < m <= dark[:, 0].min() <= dark[:, 0].max() < D
    assert c*F(m, D) == prob
    print("Hidden dimensions for the one rank-10 rate", needed)
    # A uniform coherent history. Z^l produces Fourier mode l, X^j a phase.
    x = np.arange(D)
    modes = np.exp(2j*np.pi*((x[:, None]*x[None, :]) % D)/D)/np.sqrt(D)
    close(modes.conj().T @ modes, np.eye(D))
    for l in range(D):
        close(np.roll(modes[:, l], 1), np.exp(-2j*np.pi*l/D)*modes[:, l])
    print("D=252   hidden r   distance   least and greatest rank-10 probability")
    for t in (1, 10, 126, 242, 251, 252):
        state = modes[:, :t] @ modes[:, :t].conj().T/t
        close(np.diag(state), 1/D)
        vals = np.linalg.eigvalsh(state)
        eps = 1-F(t, D)
        close(sum(abs(vals-1/D))/2, float(eps))
        low = c*F(max(0, t+m-D), t)
        high = c*F(min(m, t), t)
        close(float(c)*sum(vals[:m]), float(low))
        close(float(c)*sum(vals[-m:]), float(high))
        assert low <= prob <= high
        print(f"{D*t:20d}   {float(eps):.8f}   {float(low):.8f}  {float(high):.8f}")
    # Same mixed state, different variance among individual pure-state starts.
    eigen = np.r_[np.ones(m), np.zeros(D-m)]*float(c)
    unbiased = (abs(modes)**2).T @ eigen
    close(np.mean(eigen), float(prob))
    close(unbiased, float(prob))
    haar = float(c)**2*m*(D-m)/(D**2*(D+1))
    close(np.var(eigen)/haar, D+1)
    print("Equal means   eigenbasis to Haar variance ratio", D+1,
          "   Fourier variance zero")


if __name__ == "__main__":
    tree()
    small_tests()
    large_tests()
