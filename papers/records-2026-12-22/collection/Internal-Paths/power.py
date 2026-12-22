"""Three-outcome sign experiment. Closed sums and independent interval checks."""
from math import log, pi, sqrt, factorial
from statistics import NormalDist

import numpy as np
from scipy.stats import binom
from flint import arb, arb_mat, ctx
from equilibrium import modes, thermal, model, E
from scipy.linalg import expm


def rates(L, beta):
    a, u, b, v = modes(L)
    A, B = np.exp(-beta*a), np.exp(-beta*b)
    z = A.sum() + (2*L+1)*B.sum()
    p, q = (A @ u)/z, (B @ v)/z
    c, _, ready = thermal(L, beta)
    assert abs(p-q-c) < 3e-15 and 0 < q < p and p+q < ready
    return p, q


def risk(m, p, q):
    # Condition on the number k of nonzero signs. Split ties equally.
    k = np.arange(m+1)
    s = p+q
    r = p/s
    failure = binom.cdf((k-1)//2, k, r)
    failure += 0.5*binom.pmf(k/2, k, r)
    return float(binom.pmf(k, m, s) @ failure)


def threshold(p, q, delta):
    low, high = 0, 1
    while risk(high, p, q) > delta:
        low, high = high, 2*high
    while high-low > 1:
        k = (high+low)//2
        if risk(k, p, q) > delta:
            low = k
        else:
            high = k
    before, after = risk(low, p, q), risk(high, p, q)
    assert before > delta >= after
    b = 1-(sqrt(p)-sqrt(q))**2
    for m, err in ((low, before), (high, after)):
        assert (1-sqrt(1-b**(2*m)))/2-1e-12 <= err <= b**m/2+1e-12
    return high, before, after


def matrix_rates(N, beta):
    # Form the two shifted kernels directly, with no spectral formula.
    C = arb_mat(N, N)
    C[0, 0] = C[N-1, N-1] = 1
    for j in range(N-1):
        C[j, j+1] = C[j+1, j] = 1
    A = (C*beta).exp()
    C[0, 0] = 0
    B = (C*beta).exp()
    z = sum(A[j, j]+(2*N-1)*B[j, j] for j in range(N))
    assert z > 0
    return A[N-1, N-1]/z, B[N-1, N-1]/z, z


def certify(N, m, p, q):
    # Arb outward intervals on beta, matrix exponentials and every probability.
    ctx.prec = 192
    beta = arb(2*N+1)**2*arb(4*N).log()/arb.pi()**2
    a, b, _ = matrix_rates(N, beta)
    assert abs(a-p) < 1e-13 and abs(b-q) < 1e-13
    t = 1-a-b
    assert a > b and b > 0 and t > 0
    mass = [arb(1)]  # net sign sum 0
    for i in range(1, m+1):
        out = [arb(0) for _ in range(2*i+1)]
        for k, u in enumerate(mass):
            out[k] += b*u
            out[k+1] += t*u
            out[k+2] += a*u
        mass = out
        if i >= m-1:
            err = sum(mass[:i]) + mass[i]/2
            if i == m-1:
                assert 20*err > 1
            else:
                assert 20*err < 1


def dense_sign_check():
    for L in [1, 3, 7]:
        beta = 4*(L+1.5)**2*log(4*(L+1))/pi**2
        p, q = rates(L, beta)
        for sign in [1, -1]:
            W = [E(1)]*L
            H, S, _ = model(W[:-1]+[sign*E(1)], W)
            state = expm(-beta*H)
            block = state[-len(S):, -len(S):]/np.trace(state)
            got = [np.trace((S@S+k*sign*S)@block).real/2 for k in [1, -1]]
            np.testing.assert_allclose(got, [p, q], atol=3e-12, rtol=0)


def main():
    dense_sign_check()
    print("Dense endpoint probabilities matched for both signs at L=1,3,7.")
    print("x=0. All copies counted. Equal prior, delta=0.05")
    print("L beta p q M error(M-1) error(M) M/N interval")
    for L in [1, 3, 7, 15, 31, 127, 511, 2047]:
        N = L+1
        beta = (2*N+1)**2*log(4*N)/pi**2
        p, q = rates(L, beta)
        m, before, after = threshold(p, q, .05)
        if L <= 31:
            certify(N, m, p, q)
        print("%d %.7g %.8g %.8g %d %.9f %.9f %.6f %s" %
              (L, beta, p, q, m, before, after, m/N, "yes" if L <= 31 else "no"))
    print("M/N limit %.8f" % (1.5*log(10)))

    ctx.prec = 1024
    z95 = NormalDist().inv_cdf(.95)
    print("Fixed beta=1. Scaled contrast and log10 copy bounds for 5% error.")
    print("L (a-b)*exp(2)*(2L+1)! necessary asymptotic sufficient")
    for L in [1, 3, 7, 15, 31]:
        p, q, z = matrix_rates(L+1, arb(1))
        assert p > q > 0
        factor = (p-q)*z*factorial(2*L+1)
        assert factor >= 1
        affinity = 1-(p.sqrt()-q.sqrt())**2
        rate = -affinity.log()
        assert rate > 0
        lower = (-arb("0.19").log())/(2*rate)
        upper = arb(10).log()/rate
        estimate = z95**2*(p+q)/(p-q)**2
        print("%d %.8f %.5f %.5f %.5f" % (
            L, float(factor), *(float(t.log()/arb(10).log()) for t in (lower, estimate, upper))))


if __name__ == "__main__":
    main()
