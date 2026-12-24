"""R91 calibration. Rational upper/lower bounds, synthetic counts by default."""
from fractions import Fraction as Q
from math import isqrt, factorial
import argparse
import json

D = 17
SCALE = 10**16


def root_lo(x):
    assert x >= 0
    return Q(isqrt((x*SCALE*SCALE)//1), SCALE)


def root_hi(x):
    lo = root_lo(x)
    return lo if lo*lo == x else lo + Q(1, SCALE)


def show(x, digits=10, up=True):
    p = 10**digits
    k = -((-x*p)//1) if up else (x*p)//1
    return ("-" if k < 0 else "") + str(abs(k)//p) + "." + str(abs(k)%p).zfill(digits)


def exp_neg_upper(x):
    # Reciprocal of a positive Taylor lower bound for exp(x).
    return 1/sum(Q(x)**k/factorial(k) for k in range(100))


def basis_limit(k, n):
    L = Q(17, 2*n)
    phat = Q(k, n)
    if k == 0:
        return min(Q(1), L)
    return min(Q(1), phat + L + root_hi(L*L + 2*L*phat))


def calibration_constants(e):
    s = D*e
    assert s < 1
    r = 1-root_lo(1-s)
    ideal = (2*r-r*r/D)/D
    rms = (root_hi(e)+r/2)/(1-r/2)
    return s, r, ideal, rms


def score(data):
    n, kz, kx, zx = (data[k] for k in ("n", "z_miss", "x_miss", "zx"))
    if not (type(n) is int and n > 0 and
            all(type(k) is int and 0 <= k <= D*n for k in (kz, kx)) and
            isinstance(zx, list) and len(zx) == D and
            all(isinstance(row, list) and len(row) == D and
                all(type(k) is int and k >= 0 for k in row) and sum(row) == n for row in zx)):
        raise ValueError("Require n trials per label per arm, integer totals and 17x17 counts.")
    ez, ex = basis_limit(kz, n*D), basis_limit(kx, n*D)
    radii = root_hi(Q(68, 5*n))
    tv = max(sum(abs(Q(x, n)-Q(1, D)) for x in row)/2 for row in zx)
    t = min(Q(1), tv+radii)
    risk = 2*exp_neg_upper(Q(17, 2)) + D*(2**D)*exp_neg_upper(Q(136, 5))
    assert risk < Q(411, 10**6)
    print("scheduled trials", 3*D*n)
    print("simultaneous failure probability <=", show(risk))
    print("same-basis e_Z, e_X upper bounds", show(ez), show(ex))
    print("maximum empirical TV <=", show(tv))
    print("cross-row TV radius <=", show(radii))
    print("maximum true cross TV from uniform <=", show(t))

    # No input dimension cap needed for this part.
    sz, sx = D*ez, D*ex
    gamma = Q(1, D)-t-(4*D+1)*sz
    compatible_excluded = (gamma > 0 and sx < 1 and
        root_lo(gamma)*(root_lo(1-sx)-root_hi(sx)) > 3*root_hi(sx))
    print("compatible measurements require input dimension >= 33:", compatible_excluded)
    if max(sz, sx) >= 1:
        print("No useful recovery bound from this calibration.")
        return None

    sz, rz, iz, fz = calibration_constants(ez)
    sx, rx, ix, _ = calibration_constants(ex)
    err = (iz+ix)/2
    sigma1 = root_hi(2*t + 2*sx + (root_hi(2*sz)+rz)/(1-rz/2))
    sigma2 = root_hi(Q(2*D))*(t+fz+sx)
    sigma = min(Q(1), sigma1, sigma2)
    print("ideal average label error <=", show(err))
    print("sigma by row contraction <=", show(sigma1))
    print("sigma by Frobenius norm <=", show(sigma2))
    print("certified gap >=", show(1-sigma, up=False))
    diamond = min(Q(1), D*(2*err-err**2)/(1-sigma)) if sigma < 1 else Q(1)
    print("normalized recovery diamond upper bound at input dimension <= 17:", show(diamond))
    return diamond, compatible_excluded


def example():
    n = 34000
    rows = []
    for i in range(D):
        row = [n//D]*D
        row[i] += 510
        row[(i+1) % D] -= 510
        rows.append(row)
    return dict(n=n, z_miss=0, x_miss=0, zx=rows)


def bypass_test():
    # Coordinate supports of the pure row/column vectors. Equal amplitudes.
    rows = [{i*D+j for j in range(D)} for i in range(D)]
    cols = [{i*D+j for i in range(D)} for j in range(D)]
    for family in (rows, cols):
        for i in range(D):
            for j in range(D):
                assert len(family[i] & family[j]) == (D if i == j else 0)
    assert all(len(r & c) == 1 for r in rows for c in cols)
    # Gram of unnormalized indicators has diagonal blocks D I, off-diagonal J.
    # Its nonconstant eigenvalues are D, with the remaining pair 2D and zero.
    print("coordinate-readout bypass: input subspace", 2*D-1, "pair labels", D*D)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--counts", help="JSON counts from the specified balanced design")
    options = parser.parse_args()
    if options.counts:
        with open(options.counts, encoding="utf-8") as f:
            score(json.load(f))
    else:
        print("SYNTHETIC DESIGN EXAMPLE. No data collected.")
        diamond, excluded = score(example())
        assert diamond < Q(65, 100000) and excluded
        bypass_test()
