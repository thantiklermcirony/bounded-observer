"""R537 ordinary energy. Python 3.11, NumPy and SciPy. No files or random inputs."""
from fractions import Fraction as F
from math import isqrt
from itertools import product

import numpy as np
from scipy.optimize import linprog


def divide(a, d):
    return [F(x, d) for x in a]


MU = {
    "negative": divide([2, 5, 5], 12),
    "positive": divide([6, 3, 3], 12),
}
NU = divide([7, 1, 1], 9)


def at(a, i):
    return a[i] if 0 <= i < len(a) else F(0)


def convolve(a, b):
    return [sum(at(a, i - j) * y for j, y in enumerate(b))
            for i in range(len(a) + len(b) - 1)]


def target(k):
    a = [F(1)]
    for _ in range(k):
        a = convolve(a, NU)
    return a


def feasible(mu, B, w, r):
    assert sum(w) == 1 and min(w + r) >= 0
    c = convolve(r, B)
    assert len(c) <= 3 * len(w)
    return all(v <= mu[E % 3] * w[E // 3] for E, v in enumerate(c))


def lp(mu, k, n):
    # Residue-zero ladder of n energy levels. Variables r followed by w.
    B = target(k)
    m = 3 * n - 2 * k
    if m <= 0:
        return 0.
    A = np.zeros((3 * n, m + n))
    for e in range(m):
        A[e:e + len(B), e] = B
    for j in range(n):
        A[3*j:3*j+3, m+j] = -np.array(mu, dtype=float)
    c = np.r_[-np.ones(m), np.zeros(n)]
    res = linprog(c, A_ub=A, b_ub=np.zeros(len(A)),
                  A_eq=[1 + c], b_eq=[1], method="highs")
    assert res.success
    return -res.fun


def triples(sign):
    # Exact primal and dual for k=N=3. One dual price per energy.
    if sign == "negative":
        w = divide([33614, 54488, 3347], 91449)
        r = divide([294, 609, 330], 2258)
        y = divide([74331, 15552, 27216, 181251, 0, 0, 181251, 0, 0], 55321)
    else:
        w = divide([29022, 4366, 97], 33485)
        r = divide([59778, 3645, 0], 66970)
        y = divide([0, 0, 126846, 1458, 123930, 0, 63423, 0, 0], 33485)
    B, mu, p = target(3), MU[sign], sum(r)
    assert feasible(mu, B, w, r)
    assert min(y) >= 0
    assert all(sum(mu[i] * y[3*l+i] for i in range(3)) <= p for l in range(3))
    assert all(sum(b * y[e+j] for j, b in enumerate(B)) >= 1 for e in range(3))
    assert abs(lp(mu, 3, 3) - float(p)) < 1e-9
    return w, r


def coherent_swap(sign, w, r):
    # Direct sum of 9 ready, 27*3 successful, 9 failed states.
    mu = MU[sign]
    labels = list(product(range(3), repeat=3))
    J = np.array([sum(t) for t in labels])
    amps = np.sqrt([float(NU[a]*NU[b]*NU[c]) for a, b, c in labels])
    energy = np.r_[np.arange(9), (J[:, None]+np.arange(3)).flatten(), np.arange(9)]
    V = np.zeros((99, 99))
    for E in range(9):
        norm = float(mu[E % 3] * w[E // 3])
        for l, j in enumerate(J):
            e = E - j
            if 0 <= e < len(r):
                V[9+3*l+e, E] = amps[l] * np.sqrt(float(r[e])/norm)
        missing = 1 - np.sum(V[:, E]**2)
        assert missing >= -1e-13
        V[90+E, E] = np.sqrt(max(0., missing))
    assert np.max(abs(V[:, :9].T @ V[:, :9] - np.eye(9))) < 2e-13
    K = (V + V.T) / 4
    H0 = np.diag(energy)
    assert np.max(abs(K @ H0 - H0 @ K)) == 0.
    d, U = np.linalg.eigh(H0 + K)
    for n in range(3):
        age = 2*np.pi*n/3
        x = np.zeros(99, complex)
        x[:9] = np.sqrt(np.kron(np.array(w, float), np.array(mu, float)))
        x[:9] *= np.exp(-1j * age * (np.arange(9) % 3))
        for t in (0.73, np.pi, 2*np.pi, 4*np.pi):
            psi = U @ (np.exp(-1j*t*d) * (U.T @ x))
            yc = amps * np.exp(-1j*(age+t)*J)
            env = np.sqrt(np.array(r, float)) * np.exp(-1j*(age+t)*np.arange(3))
            expected = -1j*np.sin(t/4)*np.kron(yc, env)
            assert np.max(abs(psi[9:90] - expected)) < 3e-12
            assert abs(np.vdot(expected, expected) - np.sin(t/4)**2*float(sum(r))) < 1e-12
            if t == 4*np.pi:
                assert np.max(abs(psi + x)) < 3e-12


def negative_pair(n):
    # The variables here have a common unnormalized scale.
    L = n - 2
    a = [F(0)] * (L + 3)
    b = [F(0)] * (L + 3)
    a[L] = F(1, 49)
    for j in reversed(range(L)):
        b[j] = (1 + 20*a[j+1] + 33*b[j+1] + F(5, 2)*(a[j+2]+b[j+2]))/49
        a[j] = (1 + F(71, 2)*a[j+1] + F(73, 2)*b[j+1] - 14*b[j])/49
    C = [1 + F(217, 2)*a[j] + F(215, 2)*b[j] + 4*a[j+1] + 5*b[j+1]
         for j in range(L+1)]
    assert all(C[0] >= C[j] >= 90*(a[j]+b[j]) >= 0 for j in range(L+1))
    assert all(a[j] >= a[j+1] and b[j] >= b[j+1] for j in range(L+1))
    # Forward construction. r_0=1, later multiples of three vanish.
    r = [F(0)] * (3*n - 4)
    r[0] = F(1)
    kernel = [49, 14, 15, 2, 1]

    def coeff(E):
        return sum(x*at(r, E-i) for i, x in enumerate(kernel))

    for j in range(L+1):
        for E in (3*j+1, 3*j+2):
            if E < len(r):
                r[E] = (F(5, 2)*coeff(3*j)-coeff(E))/49
    assert min(r) >= 0 and sum(r) == C[0]
    x = [coeff(3*j) for j in range(n)]
    assert sum(x) == 15*C[0] + 36
    scale = F(27, 2)/sum(x)
    w = [y/sum(x) for y in x]
    r = [y*scale for y in r]
    assert feasible(MU["negative"], target(2), w, r)
    p = 27*C[0]/(30*C[0]+72)
    assert p == sum(r)
    return p


def shrink(mu, k, m):
    # The shorter pure ladder can be fed into the next round on success.
    B = target(k)
    d = (2*k)//3
    c = min(mu[i]/sum(B[i::3]) for i in range(3))
    joint = F(1)
    for h in reversed(range(1, m+1)):
        n = h*d+1
        p = c*F(n-d, n)
        w = [F(1, n)] * n
        r = [p/(n-d) if j % 3 == 0 else F(0) for j in range(3*(n-d)-2)]
        assert feasible(mu, B, w, r) and sum(r) == p
        joint *= p
    assert joint == c**m/(1 + m*d)
    return joint


def sqrt_lower(q):
    scale = 10**22
    return F(isqrt(q.numerator*scale**2 // q.denominator), scale)


def fidelity(sign, k):
    # Rational trial residual and weights. The upper bound covers every
    # allowed shift, including those paid for by an energy eigenstate.
    if sign == "positive":
        r = [F(1)]
    elif k == 2:
        r = divide([12005, 10682, 473], 23160)
    else:
        x = F("0.8235780977845807")
        r = [x, 1-x]
    assert min(r) >= 0 and sum(r) == 1
    mu, B = MU[sign], target(k)
    v = convolve(B, r)
    lo = sum(sqrt_lower(m*x) for m, x in zip(mu, v))**2
    d = [sqrt_lower(m/x) for m, x in zip(mu, v)]
    hi = sum(m/t for m, t in zip(mu, d))*max(
        sum(t*at(B, i-e) for i, t in enumerate(d)) for e in range(-2*k, 3))
    if (sign, k) == ("negative", 2):
        d = [F(1944, 2401), F(405, 343), F(81, 49)]
        exact = F(9457, 11664)
        assert all(x*t*t*exact == m for x, t, m in zip(v, d, mu))
        assert max(sum(t*at(B, i-e) for i, t in enumerate(d))
                   for e in range(-2*k, 3)) == 1
        assert sum(m/t for m, t in zip(mu, d)) == exact
    assert 0 <= hi - lo < F(1, 10**14)
    scale = 10**12
    a, b = int(lo*scale), int(hi*scale)+1
    assert b == a+1
    return f"[0.{a:012d}, 0.{b:012d}]"


def main():
    print("Ordinary energy. Exact target success, optimized finite battery.")
    print("N    width      pair -         pair +         triple -       triple +")
    for n in (1, 2, 3, 4, 6, 8, 12):
        values = [lp(mu, k, n) for k in (2, 3) for mu in MU.values()]
        print(f"{n:2}     {3*(n-1):2}       " + "    ".join(f"{x:.9f}" for x in values))
    print("Exact k=N=3 primal and dual, then coherent swaps at four times per age")
    for sign in MU:
        w, r = triples(sign)
        coherent_swap(sign, w, r)
        print(sign, "success", sum(r), "battery", " ".join(map(str, w)))
    print("Two 99-dimensional Hamiltonians passed, including reversal.")
    vals = {n: negative_pair(n) for n in range(2, 81)}
    for n in range(2, 21):
        assert abs(float(vals[n])-lp(MU["negative"], 2, n)) < 1e-8
    print("Exact negative pair recurrence N=2..80. Independent LP agreement N=2..20.")
    print("N=2", vals[2], "N=3", vals[3])
    for threshold in ("0.80", "0.89", "0.899", "0.8999", "0.89999"):
        n = min(n for n, p in vals.items() if p >= F(threshold))
        print("at least", threshold, "requires N", n, "width", 3*(n-1))
    for mu in MU.values():
        for k in range(2, 9):
            for m in range(1, 6):
                shrink(mu, k, m)
    print("70 exact shrinking-battery checks for k=2..8, m=1..5 and both signs.")
    for k in (2, 3):
        for sign in MU:
            print("Full acceptance, stationary work,", k, sign, fidelity(sign, k))
    print("Exact negative pair fidelity", F(9457, 11664))


if __name__ == "__main__":
    main()
