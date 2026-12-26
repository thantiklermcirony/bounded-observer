"""R192 finite-resolution Clifford inequalities. Synthetic matrices only."""
from math import hypot, sqrt
import numpy as np


def bounds(s, rho):
    high = s * sqrt((1 + rho)/(1 - rho))
    d = (2*hypot(1, s)+2.002)/s * sqrt(2/(1-rho))
    assert 1.021/hypot(1, s) <= rho
    return high, s*s/high, d


L, _, d2 = bounds(2, .46)
_, l, d10 = bounds(10, .11)
assert l-L > 5.66
assert (d2+d10)/(l-L) < 1.70 and d2+1.70*L < 12
eps = .001
f, c = 1.70*eps, 12*eps
p = c/(2-2*eps)
tau, t = sqrt(1-f-p*p), sqrt(1+f)
q, z = (f+t*p)/tau, (c+t*eps)/tau
F = (2*f+p*p+q*q)/eps
C = (max(c, 2*(1+z)*q)+c)/eps
D = max(2+eps, (2*z+z*z)/eps)
assert z/eps < 13.1 and F < 3.5 and C < 28 and D < 27
print(f"Singular value gap lower estimate {l-L:.7f}")
print(f"Rest, slope, mixed upper estimates {D:.7f}, {F:.7f}, {C:.7f} (rounded)")
print(f"Negative rest upper estimate {z/eps:.7f} (rounded)")


def norm(x):
    return np.linalg.norm(x, 2)


rng = np.random.default_rng(192)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
ntrial = 0
ncheck = 0
for copies in [1, 2, 3]:
    k = 2 * copies
    eye = np.eye(2*k)

    def jitter():
        h = rng.normal(size=eye.shape)+1j*rng.normal(size=eye.shape)
        j = h+h.conj().T
        return j/norm(j)
    for _ in range(20):
        B = np.kron(Z, np.eye(k)) + .4*eps*jitter()
        axes = [np.kron(X, np.kron(g, np.eye(copies))) + .04*eps*jitter()
                for g in (X, Y, Z)]
        assert norm(B@B-eye) <= 27*eps
        assert np.max(abs(np.linalg.eigvalsh(B)[:k]+1)) <= 13.1*eps
        lines = axes.copy()
        for i in range(3):
            for j in range(i):
                a, b = axes[i], axes[j]
                assert norm(a@b+b@a) < 14*eps
                lines.append((a+b)/sqrt(2))
        for a in lines:
            assert norm(B@a+a@B) < 28*eps and norm(a@a-eye) < 3.5*eps
            spaces = {}
            for s in (0, -2, 2, -10, 10):
                w, v = np.linalg.eigh(B+s*a)
                assert np.max(abs(w[k:]-hypot(1, s))) <= eps
                spaces[s] = v[:, k:]
            for s, cap in ((2, .46), (10, .11)):
                assert norm(spaces[s].conj().T@spaces[-s]) <= cap
            for s in (-17, -4.2, .5, 3.1):
                w = np.linalg.eigvalsh(B+s*a)
                e = hypot(1, s)
                delta = eps*(27+28*abs(s)+3.5*s*s)
                assert np.max(abs(abs(w)-e)) <= delta/(e+sqrt(e*e-delta))
                assert np.count_nonzero(w > 0) == k
                ncheck += 1
        ntrial += 1
print(ntrial, "perturbed 3-axis pencils,", ncheck, "unused-setting tests passed.")
