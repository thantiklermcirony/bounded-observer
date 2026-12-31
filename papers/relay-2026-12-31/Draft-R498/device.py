"""Qutrit plus a 48-dimensional catalyst. Direct local matrix calculation."""
from math import comb, sqrt
import numpy as np

I = np.eye(8)
n = np.arange(8)
w = np.array([j.bit_count() for j in range(8)])
H = np.array([[(-1)**(int(i & j).bit_count()) for j in n] for i in n]) / sqrt(8)
p = np.sqrt([comb(3, j)/8 for j in range(4)])
feed = np.kron(p[:, None], I)
e = np.repeat(2*np.arange(4), 8) + np.tile(w, 4)


def outer(j):
    return np.outer(H[:, j], H[:, j])


def near(x, y):
    assert np.max(np.abs(x-y)) < 3e-12


def correction(L, b, t, c):
    K = np.zeros((8, 32))
    for u, weight in enumerate(p):
        K[:, 8*u:8*u+8] = np.where(2*u+w == b+w[:, None], L/weight, 0.)
    near(K@feed, L)
    near((b+w[:, None]-e)*K, 0)
    z, U = np.linalg.eigh(K.T@K)
    assert max(z)*t*t < 1
    F = (U*np.sqrt(1-t*t*z)) @ U.T
    near((e[:, None]-e)*F, 0)
    near(F.T@F+t*t*K.T@K, np.eye(32))
    out = sum(A@c@A.T for A in (F@feed).reshape(4, 8, 8))
    return out + t*t*L@c@L.T


def check(t):
    s = t*t
    c = (1-3*s/4)*outer(0)+(s/4)*sum(outer(j) for j in (1, 2, 4))
    total, signal, pos, neg = np.zeros_like(c), 0., 0., 0.
    for j in (1, 2, 4):
        # Success and failure are orthogonal in output signal energy.
        X = I[n ^ j]
        K = np.hstack([X*np.array((n & j) != 0), X*np.array((n & j) == 0)])*sqrt(2)
        energy = np.hstack((w, w+2))
        near((1+w[:, None]-energy)*K, 0)
        F = np.diag(np.sqrt(1-s*np.diag(K.T@K)))
        near(F.T@F+s*K.T@K, np.eye(16))
        A = np.vstack((I, I))/sqrt(2)
        f, g = (F@A).reshape(2, 8, 8)
        y = t*K@A
        total += f@c@f.T + g@c@g.T + y@c@y.T
        signal += np.trace(y@c@f.T)
        pos += np.trace((y+I)@c@(y+I).T)/4
        neg += np.trace((y-I)@c@(y-I).T)/4
        # Unanimous neighbors. In the X basis the corrected defect is
        # the unique minus or the unique plus, respectively.
        ep = np.outer(H[:, 0], H[:, j])
        em = np.outer(H[:, 7], H[:, 7 ^ j])
        total += correction((ep+em)/sqrt(2), 2, t, c)
        total += correction((ep-em)/sqrt(2), 3, t, c)
    out = total/9
    near(np.trace(out), 1)
    assert min(np.linalg.eigvalsh(out)) > -1e-13
    # The loading blocks are stationary. Only the reset block changes.
    defect = np.linalg.norm(out-c, ord="nuc")/2
    amp = signal/27
    diff = (pos-neg)/45
    near(diff, t*(1-s/2)/15)
    near(amp, t*(1-s/2)*(1+sqrt(1-2*s))/(18*sqrt(2)))
    print(f"{t:.3f} {defect/3/t**6:.6f} {amp/t:.6f} {defect/10/t**6:.6f} {diff/t:.6f}")
    return defect/t**6


print("t  signal_error/t^6  amplitude/t  reader_error/t^6  row_gap/t")
ratios = [check(t) for t in (.16, .12, .08, .06, .04, .03)]
assert min(ratios) > 0 and max(ratios) < 1.2*min(ratios)
print("Nine trial branches, six strengths. Coherent test and both reader signs.")
