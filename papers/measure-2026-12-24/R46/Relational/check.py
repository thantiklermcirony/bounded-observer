"""Run with Python 3.12. Pass --exact to use only the standard library."""
from fractions import Fraction as F
from math import isqrt, sqrt, sin, pi
import sys

KS = [0, 33, 105, 273]
SHELLS = [4, 16]
PRIORS = [{0: F(2, 5), 105: F(3, 5)}, {33: F(7, 8), 273: F(1, 8)}]
LAWS = [{k: F(1)} for k in KS] + PRIORS
HALF = F(1, 2)
C = (1-F(8, 31)/6)**2
TABLE = [(9361, 9459), (8437, 8656), (7320, 7652), (6263, 6666),
         (8948, 9103), (8369, 8596)]


def root(x, upper):
    scale = 10**15
    i = isqrt(int(x*scale**2))
    assert F(i, scale)**2 <= x < F(i+1, scale)**2
    return F(i+int(upper), scale)


def mean(law, offset, up):
    return sum(b*root(k+m*m+offset, up)/2 for k, b in law.items() for m in SHELLS)


def gap2(k, m, up):
    # An upper bound on the denominator gives a lower bound on the ratio.
    return 1/(root(k+m*m+HALF, not up)+root(k+m*m-HALF, not up))**2


def exact():
    assert C == F(89, 93)**2
    for sign in [-1, 1]:
        offsets = sign*HALF
        lo = mean(PRIORS[0], offsets, False) - mean(PRIORS[1], offsets, True)
        hi = mean(PRIORS[0], offsets, True) - mean(PRIORS[1], offsets, False)
        assert (hi < 0 if sign == -1 else lo > 0)
    for law in PRIORS:
        assert sum(b*(k+m*m)/2 for k, b in law.items() for m in SHELLS) == 199
    for law, (a, b) in zip(LAWS, TABLE, strict=True):
        w = {(m, u): sum(v*gap2(k, m, u) for k, v in law.items())
             for m in SHELLS for u in (False, True)}
        lo = C*w[4, False]/(C*w[4, False]+w[16, True])
        hi = w[4, True]/(w[4, True]+C*w[16, False])
        assert F(a, 10000) < lo <= hi < F(b, 10000)
    assert all(TABLE[i][0] > TABLE[i+1][1] for i in (0, 1, 2, 4))
    print("All six interval enclosures and both moment-matching signs certified.")
    weights = [F(j, 10) for j in (1, 2, 3, 4)]
    rows = [[F(1, k+b) for k in KS] for b in (16, 17, 256, 257)]
    for row in rows:
        row.append(13*sum(a*b for a, b in zip(row, weights)))
    for i in range(4):
        assert rows[i][i]
        rows[i] = [x/rows[i][i] for x in rows[i]]
        for j in range(4):
            if j != i:
                rows[j] = [x-rows[j][i]*y for x, y in zip(rows[j], rows[i])]
    raw = [row[-1] for row in rows]
    assert [x/sum(raw) for x in raw] == weights
    print("Exact normalized mixture inversion from the four limiting rates passed.")


def matrices():
    import numpy as np
    # The shell basis here is the two eigenvectors of the mass operator.
    G = np.kron(np.diag([16., 256.]), np.eye(2)) + np.kron(np.eye(2), np.diag([-.5, .5]))
    def delta(b):
        return float(mean(PRIORS[0], b, False)-mean(PRIORS[1], b, False))
    p = -delta(-HALF)/(delta(HALF)-delta(-HALF))
    ready = np.array([sqrt(1-p), sqrt(p)])
    initial = np.kron(np.ones(2)/sqrt(2), ready)
    click = np.array([-sqrt(p), sqrt(1-p)])
    spectra = {k: np.sqrt(k+np.diag(G)) for k in KS}
    moments = [[sum(float(b)*((initial**2) @ (spectra[k]**j)) for k, b in law.items())
                for j in (1, 2)] for law in PRIORS]
    assert max(abs(np.subtract(*moments))) < 1e-12
    print(f"Ready upper weight {p:.9f}. Shared moments {moments[0][0]:.9f}, {moments[0][1]:.9f}.")
    for law, (lo, hi) in zip(LAWS, TABLE):
        for t in np.linspace(.01, 8, 300):
            probs = np.zeros(2)
            for k, weight in law.items():
                state = (np.exp(-1j*t*spectra[k])*initial).reshape(2, 2)
                probs += float(weight)*abs(state @ click)**2
            assert lo/10000 < probs[0]/sum(probs) < hi/10000
    print("1800 conditional clock-event comparisons passed.")
    gaps = sorted({u-v for e in spectra.values() for u in e for v in e if u > v})
    for e in spectra.values():
        diff = e[:, None]-e[None, :]
        avg = np.outer(initial, initial).astype(complex)
        for gap in gaps:
            avg *= np.sinc(diff/gap)*np.exp(-1j*pi*diff/gap)
        assert abs(avg-np.diag(initial**2)).max() < 1e-12
    print(f"One sum of {len(gaps)} uniforms dephases all four spectra.")
    # A common unrecorded exposure law extending well past the early window.
    for k in KS:
        h = 2.**-18
        def rate(m):
            g = k+m*m
            d = h/(sqrt(g+h/2)+sqrt(g-h/2))
            return sum(sin(alpha*d/2)**2 for alpha in (1., 3., 10., 90., 500.))
        r = rate(4)/(rate(4)+rate(16))
        assert abs(r-(k+256)/(2*k+272)) < 2e-9
        assert abs((256-272*r)/(2*r-1)-k) < 1e-6
    print("Weak-gap inversion passed for all four sources.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    exact()
    if "--exact" not in sys.argv:
        matrices()
