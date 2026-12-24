"""R78 Record/Bounds.md. Exact rational interval arithmetic for the cycle test.

Run python -B bounds.py. No files are written and no third-party packages needed.
Give certified_ratio tables of integers or Fractions, not rounded binary floats.
"""
from fractions import Fraction as F
from math import exp, isqrt

if not __debug__:
    raise RuntimeError("Enable assertions for the replay.")

J = range(3)


def inverse(Y):
    A = [[F(Y[i][j]) for j in J] + [F(i == j) for j in J] for i in J]
    for j in J:
        k = max(range(j, 3), key=lambda i: abs(A[i][j]))
        if not A[k][j]:
            raise ValueError("Singular observed table")
        A[j], A[k] = A[k], A[j]
        A[j] = [x / A[j][j] for x in A[j]]
        for i in J:
            if i != j:
                A[i] = [x - A[i][j]*z for x, z in zip(A[i], A[j])]
    return [row[3:] for row in A]


def multiply(A, B):
    return [[sum(A[i][k]*B[k][j] for k in J) for j in J] for i in J]


def sqrt_out(q, scale=10**12):
    assert q >= 0
    a = isqrt(int(q*scale**2))
    low = F(a, scale)
    high = low if low*low == q else F(a+1, scale)
    assert low*low <= q <= high*high
    return low, high


def entry(X, Y, eX, eY, i, j):
    """Enclose one entry of X_true @ inverse(Y_true) in row i, column j."""
    Z = inverse(Y)
    row = multiply(X, Z)[i]
    lengths = [sum(abs(Z[k][l]) for k in J) for l in J]
    slack = 1 - eY*sum(lengths)
    if slack <= 0:
        raise ValueError("Insufficient conditioning for the entry certificate")
    radius = lengths[j]*(eX+eY*sum(map(abs, row)))/slack
    return row[j]-radius, row[j]+radius


def certified_ratio(H, G, eH, eG):
    """Near the positive target cycle. H and G are observed half-differences."""
    assert min(eH, eG) >= 0
    u0, u1 = entry(G, H, eG, eH, 0, 2)
    w0, w1 = entry(H, G, eH, eG, 2, 0)
    if min(u0, w0) <= 0:
        raise ValueError("No resolved positive cycling coefficient")
    lo = max(w0, sqrt_out(w0/u1)[0])
    hi = min(1/u0, sqrt_out(w1/u0)[1])
    if lo > hi:
        raise ValueError("No reversible orthogonal-axis fit in these intervals")
    return lo, hi


def diag(a, v, b):
    return [[a, 0, 0], [0, v, 0], [0, 0, b]]


def example():
    # Synthetic observations. All comparisons below use rational enclosures.
    H = diag(F(1, 2), F(1, 2), F(1, 2))
    G = [[0, 0, F(501, 1000)], H[0], H[1]]
    e = F(3, 1000)
    g = F(1, 2)-3*e
    sqrt3_hi = sqrt_out(F(3))[1]
    residual = F(1, 1000)
    eta = residual+sqrt3_hi*(2*e)
    d = eta/g
    lo, hi = certified_ratio(H, G, e, e)
    assert F(".98589") < lo <= 1 <= hi < F("1.01027")
    assert F(".97679") < 1-d and 1/(1-d) < F("1.02376")
    amax = 1/sqrt_out(1+2*(1-d)**2)[0]
    gap = amax*max(1-lo, 1-1/hi)
    assert gap < F(".00830")
    failure = g*(1-1/F("1.05")) - 2*e*sqrt3_hi
    assert failure > F(".01298")
    print("Synthetic diagonal test. Decimal displays rounded to nearest.")
    print("Ratio from row conditioning     %.9f to %.9f" % (1-d, 1/(1-d)))
    print("Ratio from individual entries   %.9f to %.9f" % (lo, hi))
    print("Absolute contrast gap cap        %.9f" % gap)
    print("Residual floor for factor 1.05   %.9f" % failure)
    print("Illustrative sampling risk cap   %.9f" % (36*exp(-9)))
    # A general ball detector with oblique directions pays the extra sqrt(3).
    delta = d*sqrt3_hi
    assert F(".95981") < 1-delta and 1/(1-delta) < F("1.04188")


def controls():
    # Unknown, non-orthogonal preparations and an imperfect rational rotation.
    X = [[F(4, 5), F(1, 5), 0], [0, F(3, 5), F(-1, 5)],
         [F(1, 10), 0, F(7, 10)]]
    for j in J:
        assert sum(X[i][j]**2 for i in J) <= 1
    c, s = F(24, 25), F(7, 25)
    R = [[s, 0, c], [c, 0, -s], [0, 1, 0]]
    assert multiply(R, list(zip(*R))) == diag(1, 1, 1)
    M = diag(F(2, 5), F(1, 2), F(3, 5))
    H = multiply(M, X)
    G = multiply(multiply(M, R), X)
    for e in [F(0), F(1, 1000), F(1, 500)]:
        for k in range(16):
            HH = [[H[i][j]+e*(-1)**((i+1)*(j+1)+k) for j in J] for i in J]
            GG = [[G[i][j]+e*(-1)**((i+k)*(j+k)+k//2) for j in J] for i in J]
            lo, hi = certified_ratio(HH, GG, e, e)
            assert lo <= F(3, 2) <= hi
            if not e:
                assert lo == hi == F(3, 2)
    # With an exact signed permutation the lower bound on the defect is sharp.
    P = [[0, 0, 1], [1, 0, 0], [0, 1, 0]]
    MP, PM = multiply(M, P), multiply(P, M)
    assert max(sum((MP[i][j]-PM[i][j])**2 for j in J) for i in J) == F(1, 5)**2
    # A relabelled output passes algebraically with the wrong gain.
    assert certified_ratio(H, multiply(P, H), F(0), F(0)) == (1, 1)
    # A dissipative pre-gate gives a different false inference under reversibility.
    half = diag(F(1, 2), F(1, 2), F(1, 2))
    attenuated = [[F(9, 20)*x for x in row] for row in P]
    assert certified_ratio(half, attenuated, F(0), F(0)) == (F(10, 9), F(10, 9))
    # One-dimensional probes cannot calibrate all axes.
    line = [[F(1, 10)]*3 for _ in J]
    assert multiply(P, line) == line
    try:
        certified_ratio(line, line, F(0), F(0))
    except ValueError:
        pass
    else:
        raise AssertionError("Singular probes must be rejected")
    print("Dense settings, sign perturbations, sharpness and failure controls passed.")


if __name__ == "__main__":
    example()
    controls()
