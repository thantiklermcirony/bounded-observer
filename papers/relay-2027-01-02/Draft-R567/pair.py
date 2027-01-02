"""Mixed paired routes, quartic correction and exact finite obstruction.

NumPy only. The unpaired matrices serve as a verification oracle. A paired
instrument below gets word fringes and has no such oracle.
"""
from fractions import Fraction
from itertools import combinations, product
from math import factorial, pi

import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

rng = np.random.default_rng(951567)


def dag(a):
    return a.conj().T


def tau(a):
    return np.trace(a) / len(a)


def op(a):
    return np.linalg.norm(a, 2)


def phase(a):
    w, v = np.linalg.eigh(a)
    return (v * np.exp(1j*w)) @ dag(v)


def imag(a):
    return (a - dag(a)) / (2j)


def paired(u):
    return np.kron(u, u.conj())


def deriv(a):
    I = np.eye(len(a))
    return np.kron(a, I) - np.kron(I, a.T)


def traceless(q):
    z = rng.normal(size=(q, q)) + 1j*rng.normal(size=(q, q))
    z = z + dag(z)
    z -= tau(z)*np.eye(q)
    return z/op(z)


def fringe(qword):
    # The control X mean with a mixed carrier and an idle second route.
    return tau(qword).real


def paired_estimate(c, U):
    """Only paired words, real fringe means, coefficients."""
    nu = np.array([(1 - fringe(v @ v))/2 for v in U])
    gram = np.array([[(fringe(u @ dag(v)) - fringe(u @ v))/2
                      for v in U] for u in U])
    assert np.allclose(np.diag(gram), nu)
    weighted = c * (1 + nu/4)
    return (c @ gram @ c)/2, (weighted @ gram @ weighted)/2


def precision():
    for q in (2, 3, 4, 6):
        for _ in range(8):
            A = [traceless(q) for i in range(4)]
            c = rng.normal(size=4)
            c /= np.abs(c).sum()
            u, v = A[:2]
            assert abs(tau(np.linalg.matrix_power(deriv(u), 3) @ deriv(v))
                       - 2*tau(u @ u @ u @ v) - 6*tau(u @ u)*tau(u @ v)) < 1e-12
            for r in (.3, .15, .075, .0375):
                W = [phase(r*z) for z in A]
                P = [paired(w) for w in W]
                raw, corrected = paired_estimate(c, P)
                H = sum(x*imag(w) for x, w in zip(c, W))
                target = tau(H @ H).real
                assert abs(raw - target) <= 8*r**4 + 1e-14
                assert abs(corrected - target) <= 32*r**6 + 1e-14
                for w, p in zip(W, P):
                    assert op(imag(p) - deriv(imag(w))) <= op(w - np.eye(q))**3 + 1e-13
    print("32 trace identities, 128 covariance comparisons and 512 cubic bounds passed.")


def random_routes():
    # Three small, noncommuting, determinant-one loops. Signed sampler.
    c = np.array([.2, -.3, .5])
    q = 3
    rngs = [traceless(q) for k in c]
    previous = 100.
    print("radius  steps  exact paired fringe   ideal paired fringe")
    for n in (4, 8, 16, 32, 64, 128, 256):
        r = 1/n
        words = [phase(r*h) for h in rngs]
        H = sum(a*imag(u) for a, u in zip(c, words))
        signed = [u if a > 0 else dag(u) for a, u in zip(c, words)]
        K = sum(abs(a)*paired(u) for a, u in zip(c, signed))
        assert op(K - phase(deriv(H))) <= 5*r*r
        actual = fringe(np.linalg.matrix_power(K, n))
        ideal = abs(tau(phase(n*H)))**2
        assert abs(actual - ideal) <= 5*n*r*r
        assert abs(actual - ideal) < previous
        previous = abs(actual - ideal)
        if n == 4:
            exhaustive = 0.
            for label in product(range(3), repeat=n):
                w = np.eye(q)
                p = np.eye(q*q)
                weight = 1.
                for i in label:
                    w = signed[i] @ w
                    p = paired(signed[i]) @ p
                    weight *= abs(c[i])
                assert op(p - paired(w)) < 1e-12
                exhaustive += weight*abs(tau(w))**2
            assert abs(actual - exhaustive) < 1e-12
        print(f"{r:.7f} {n:4d}   {actual:.9f}           {ideal:.9f}")
    print("All 81 four-pulse histories and seven averaged fringes passed.")


def ordinary_cost(D):
    q = len(D[0])
    return sum(q - np.trace(a @ dag(b) @ c @ dag(a) @ b @ dag(c)).real
               for a, b, c in combinations(D, 3))


def gradient_terms(D):
    # Left direction (T,0,-T,0,0). Insert T before a positive occurrence
    # and after a reversed occurrence, then rotate the trace to T first.
    weights = [1, 0, -1, 0, 0]
    terms, coeff = [], []
    for i, j, k in combinations(range(5), 3):
        ids = [i, j, k, i, j, k]
        loop = [dag(D[d]) if h%2 else D[d] for h, d in enumerate(ids)]
        for h, d in enumerate(ids):
            if weights[d]:
                split = h + h%2
                terms.append(np.linalg.multi_dot(loop[split:] + loop[:split]))
                coeff.append(weights[d] * (-1)**h)
    return np.array(coeff), terms


def twin(theta, sign):
    C = np.diag(np.exp(1j*theta*np.array([1., 0., -1.])))
    D = np.roll(np.eye(3), 1, axis=0)
    return [np.kron(C, C if sign == 1 else C.conj()),
            np.kron(D, D)] + [np.eye(9)]*3


def answer(theta, sign):
    s = np.sin
    if sign == 1:
        return 2*(s(2*theta)+s(4*theta))**2+4*(s(2*theta)+s(theta))**2
    return 12*s(3*theta)**2


def exact_leading():
    def square(xs, n):
        def coeff(k):
            return Fraction((-1)**((k-1)//2)*sum(x**k for x in xs), factorial(k))
        return sum(coeff(k)*coeff(n-k) for k in range(1, n, 2))
    for n, val in [(2, 0), (4, 0), (6, 126), (8, -255)]:
        assert 2*square((2, 4), n)+4*square((2, 1), n)-12*square((3,), n) == val


def obstruction():
    # Partial transpose: matrix unit |a,b><c,d| maps to |a,d><c,b|.
    perm = np.arange(81).reshape(3, 3, 3, 3).transpose(0, 3, 2, 1).ravel()
    print("theta      fundamental plus   fundamental minus   difference/theta^6")
    for t in (pi/3, .1, .05, .025):
        plus, minus = [twin(t, sign) for sign in (1, -1)]
        for u, v in zip(plus, minus):
            assert np.max(abs(paired(u)[np.ix_(perm, perm)] - paired(v))) < 1e-12
        result = []
        estimates = []
        for sign, doors in ((1, plus), (-1, minus)):
            coeff, W = gradient_terms(doors)
            M = sum(x*imag(w) for x, w in zip(coeff, W))
            assert abs(tau(M)) < 1e-12
            result.append(np.trace(M @ M).real/16)
            assert abs(result[-1] - answer(t, sign)) < 1e-11
            T = traceless(9)
            def perturb(e):
                A = list(doors)
                A[0], A[2] = phase(e*T) @ A[0], phase(-e*T) @ A[2]
                return ordinary_cost(A)
            eps = 1e-5
            direct = (perturb(eps) - perturb(-eps))/(2*eps)
            assert abs(direct - np.trace(M @ T).real) < 1e-7
            estimates.append(paired_estimate(coeff, [paired(w) for w in W]))
        assert np.max(abs(np.subtract(*estimates))) < 1e-11
        if t < .2:
            assert abs(estimates[0][1] - 16*result[0]/9) <= 32*(4*t)**6*np.sum(abs(coeff))**2
        print(f"{t:.7f} {result[0]:17.10f} {result[1]:17.10f} {(result[0]-result[1])/t**6:17.6f}")
    print("Four indistinguishable pairs, eight direct derivatives and exact leading terms passed.")


if __name__ == "__main__":
    precision()
    random_routes()
    exact_leading()
    obstruction()
