"""Sharp extrapolation checks. Python 3.11, NumPy, assertions enabled."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial
import numpy as np


def norm(d, s):
    return F(comb(2*d+s, d), comb(d+s, d))


def factor(d, s):
    """Multiplier on the sum for the coalesced limit."""
    if s == 0:
        return F(comb(2*d, d) - 2)
    return (norm(d, s) - 1)/(1 - 1/norm(d, s-1)) - 1


@lru_cache(None)
def moments(d, r):
    # Fourier coefficients of (2+2*r*cos(theta))**d.
    return [sum(comb(d, i)*comb(i, (i-j)//2)*2**(d-i)*r**i
                for i in range(j, d+1, 2)) for j in range(d+1)]


def cost(d, q, r):
    h = moments(d, r)
    # Positive powers except the leading one contribute to the forecast.
    return sum(a*b*h[abs(i-j)] for i, a in enumerate(q)
               for j, b in enumerate(q)) - q[0]**2 - 1


def trial(d, s, r):
    # Monic polynomials from orthogonalization on the circle.
    # The certificate uses only cost(), so any trial polynomial suffices.
    h = moments(d, r)
    q, n = [F(1)], h[0]
    for t in range(1, s+1):
        rev = q[::-1] + [F(0)]
        a = -sum(b*x for b, x in zip(q, h[1:]))/n
        q = [x + a*y for x, y in zip([F(0)] + q, rev)]
        if t == s:
            return [x + a*y/(n-1) for x, y in zip(q, rev)]
        n *= 1-a*a


def certify(d, s):
    target = factor(d, s)
    assert target >= 2**d-1
    def split(left, right, depth):
        assert depth < 12
        q = trial(d, s, right)
        assert q[-1] == 1
        hi = cost(d, q, right)
        if right == 1:
            assert hi == target
        assert hi <= target
        if cost(d, q, left) <= target:
            return 1
        mid = (left+right)/2
        return split(left, mid, depth+1) + split(mid, right, depth+1)
    return split(F(0), F(1), 0)


def infinite_range():
    # Coefficients in ascending powers of x=s-2 for the induction step.
    def polynomial(pairs):
        a = [1]
        for u, v in pairs:
            a = [u*j + v*k for j, k in zip(a+[0], [0]+a)]
        return a
    p = polynomial([(3, 1)] + [(22+i, 11) for i in range(1, 12)])
    q = polynomial([(12+i, 6) for i in range(1, 7)]*2)
    c = [a-128*b for a, b in zip(p, q)]
    assert len(c) == 13 and min(c) > 0
    assert min(norm(5*t, t)/128**t for t in (1, 2)) > F(59, 100)
    assert F(1, 2)*F(75, 74)**2 < F(59, 100) - F(1, 128)
    print("Induction polynomial, ascending coefficients", c)


def jacobi():
    # Direct moment identities, including degrees above the weight's bandwidth.
    tested = 0
    for d in range(2, 11):
        for j in range(1, 17):
            q = [(-1)**(j-l)*comb(j, l)*F(factorial(d+j-l-1)*factorial(d+l),
                                           factorial(d-1)*factorial(d+j))
                 for l in range(j+1)]
            assert q[-1] == 1 and q[0] == F((-1)**j*d, d+j)
            assert all(abs(x) <= comb(j, l) for l, x in enumerate(q))
            for i in range(j+1):
                entry = sum(a*comb(2*d, d+i-l) for l, a in enumerate(q)
                            if abs(i-l) <= d)
                assert entry == (norm(d, j) if i == j else 0)
            tested += 1
    print("Exact circular Jacobi checks", tested)
    for d in range(2, 51):
        c = comb(2*d, d)-1
        assert factor(d, 1) == c-F(comb(2*d, d-1)**2, c)
    for m in range(2, 101):
        assert factor(2, m-1) == F((m+1)**2, sum(i*i for i in range(1, m+1)))
    print("Exact one-extra-count checks 49, two-level checks 99")


def finite_ranges():
    pairs = pieces = 0
    for d in range(3, 28):
        s = 1
        counts = []
        while factor(d, s) >= 2**d-1:
            counts.append(certify(d, s))
            s += 1
        pairs += len(counts)
        pieces += sum(counts)
        print("D=%2d  certified s=1..%2d  pieces by s" % (d, s-1), *counts)
    print("Exact finite certificates", pairs, "pairs,", pieces, "intervals")
    for d, s in [(3,1), (4,1), (6,2), (10,5), (27,0), (27,1), (27,5), (27,14)]:
        m = d+s-1
        print("D=%d M=%d next over mean %.10g" % (d, m, m*factor(d, s)))
    assert factor(3, 1) == F(136, 19)
    assert factor(27, 15) < 2**27-1


def gram(d, m, k, phases):
    # Rows are Newton divided differences, with no division by phase gaps.
    z = np.exp(1j*np.array(phases))
    h = np.zeros((d, k+1), dtype=complex)
    h[0] = z[0]**np.arange(k+1)
    for i in range(1, d):
        for j in range(1, k+1):
            h[i, j] = h[i-1, j-1] + z[i]*h[i, j-1]
    a = h[1:, 1:m+1].T
    _, r = np.linalg.qr(a, mode="reduced")
    return np.linalg.norm(np.linalg.solve(r.T, h[1:, k]))**2


def numerical():
    rng = np.random.default_rng(545852)
    checked = 0
    for d in range(2, 8):
        for m in (d, d+1, 2*d, 4*d):
            k = m+1
            lim = gram(d, m, k, np.zeros(d))
            assert np.isclose(lim, float(factor(d, k-d)), rtol=1e-8)
            for _ in range(8):
                phases = rng.uniform(-np.pi, np.pi, d)
                value = gram(d, m, k, phases)
                # Independent least squares directly in the exponential basis.
                v = np.exp(1j*np.outer(np.arange(k+1), phases))
                a = v[:, 1:] - v[:, :1]
                b = np.linalg.lstsq(a[1:k].T, a[k], rcond=None)[0]
                assert np.isclose(value, np.linalg.norm(b)**2, rtol=1e-7)
                assert value < lim*(1+1e-8)
                checked += 1
    print("Distinct phase checks against least squares", checked)
    for d, m in [(3, 3), (4, 4), (5, 6), (6, 7)]:
        k = m+1
        ratios = []
        for gap in (.2, .08, .02):
            z = np.exp(1j*gap*np.arange(d))
            v = z[None, :]**np.arange(k+1)[:, None]
            a = v[:, 1:] - v[:, :1]
            _, r = np.linalg.qr(a[1:k], mode="reduced")
            w = np.linalg.solve(r, np.linalg.solve(r.conj().T, a[k].conj()))
            w = np.r_[-sum(w), w]
            psi = np.sqrt(abs(w)/sum(abs(w)))
            h = psi*w.conj()/abs(w)
            s = np.eye(d)-2*np.outer(h, h.conj())
            assert abs(np.vdot(h, psi)) < 1e-11
            p = [np.linalg.norm(s@(row*psi)-row*(s@psi))**2/4 for row in v]
            ratios.append(p[k]/sum(p[1:k])/float(factor(d, k-d)))
        assert ratios[0] < ratios[1] < ratios[2] < 1.00001 and ratios[2] > .995
        print("Reflection D=%d M=%d fractions of optimum %.6f %.6f %.6f"
              % (d, m, *ratios))


if __name__ == "__main__":
    infinite_range()
    jacobi()
    finite_ranges()
    numerical()
