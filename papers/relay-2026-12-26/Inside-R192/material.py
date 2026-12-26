"""R192 finite matter model. Run with Python 3.10+ and no third-party packages.

The certificate uses rational arithmetic with explicit upper bounds on pi and
square roots. The independent finite occupation simulation uses floating point
and the unmollified limiting shape. Its numbers are illustrative.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial, fsum, pi, sqrt, cos, sin


def moment(j):
    return F(4 ** (3*j) * factorial(3*j)**2, factorial(6*j+1))


N, M, lam = 63, 189, 768768
e, H = F(1, 16384), F(1025, 2)
L, F1, F2 = 1 + 2*e, moment(1), moment(2)
eta = F1/(H*F2)
d = eta**2 * F2/(9*N*F1)
w_over_pi = 9*N*L/(lam*eta**2*F2)
C_over_pi = lam*w_over_pi*eta*F1/(6*L)
assert M == 3*N and N % 2 == 1 and 4*C_over_pi % 2 == 1
assert C_over_pi == M*H/2 and N*lam*w_over_pi*eta**2*F2/(8*L*M*M) == F(1, 8)
assert lam*w_over_pi*d*F1/(2*L) == F(1, 2)
assert lam*w_over_pi*(3*d/2)*F1/(6*L) == F(1, 4)


def certify():
    pi_hi, rt3, rtM = F(22, 7), F(1733, 1000), 14
    assert rt3**2 > 3 and rtM**2 > M
    r = 2*eta
    assert 0 < d < 3*d/2 < r < 1
    v, y = 20*L*r, 600*L*L*r
    p_lo = 1-r-v
    p_hi = (1+r+v)/(3*(1-r))
    num_lo, gap = 4*p_lo-y, 8*(1-r)-v-y
    den_hi = 3*(4*(1+r)+v)
    assert p_lo > F(89, 100) and p_hi < 1
    assert num_lo/den_hi > F(33, 1000) and gap > 0
    print("Smooth pulse, rational bounds (decimal displays rounded)")
    print(f"eta={float(eta):.12f} w={pi*float(w_over_pi):.9f} d={float(d):.12g}")
    print(f"3p/rho0 >= {float(p_lo):.8f}, p/rho <= {float(p_hi):.8f}")
    print(f"cs^2 in [{float(num_lo/den_hi):.8f}, {float(1-gap/den_hi):.8f}]")
    da = pi_hi/8*24*e**2*F1/F2
    zeta = pi_hi/(72*H**2*(1-d)**2)
    assert da < F(5, 10**8) and zeta < F(167, 10**9)
    losses = []
    for a, ell in ((1, 2), (2, 1)):
        n = M-ell
        moment4 = 3*n*n-2*n
        assert moment4 + 2*F(ell**2, 3)*n + F(ell**4, 9) < 3*M*M
        K = 3*a**3*pi_hi*eta/(16*(1-a*eta)**3)
        rms = 2*ell*K*rt3 + 4*ell*a*a*da*rtM
        losses.append(rms**2/(8 if a == 1 else 4) + 2*zeta)
    q1_hi, q2_lo = losses[0], 1-losses[1]
    score_lo = q2_lo-2*q1_hi
    assert q1_hi < F(16, 10**6) and q2_lo > F(99952, 10**5)
    assert score_lo > F(99948, 10**5)
    print(f"A error <= {float(da):.8g}, one transfer error <= {float(zeta):.8g}")
    print(f"q1 <= {float(q1_hi):.9f}, q2 >= {float(q2_lo):.9f}, S >= {float(score_lo):.9f}")
    miss = F(4, 5)**N
    assert miss < F(8, 10**7) and (1-miss)*score_lo > F(99948, 10**5)
    assert 3**3*N**2 < (2*4)**6  # sqrt(3) N^(1/3)/2 < 4
    print(f"Optional uniform-mode access miss at f=1/5 = {float(miss):.8g}")
    print(f"Mean counterfeit relative mismatch = {1/(4*int(C_over_pi)):.8g}")


# Independent calculation in the limit e=0. Keep signs of the square-root
# phase through order 12 and reduce the result mod 2 pi as a rational.
fac = 9*N*N/(eta**2*F2)
coeff = F(1)
terms = []
for power in range(1, 13):
    coeff *= (F(1, 2) - (power-1))/power
    terms.append(fac*coeff*moment(power))
assert F(22, 7)*fac*(2*eta)**13/(1-2*eta) < F(1, 10**15)


@lru_cache(None)
def wave(m, dose):
    t = m*dose
    angle = F(0)
    for term in reversed(terms):
        angle = (angle + term)*t
    x = pi*float(angle % 2)
    return complex(cos(x), -sin(x))


def flips(K, dose):
    """Flip probabilities for K active slots, a function of summed X or Y."""
    waves = [wave(K-2*v, dose) for v in range(K+1)]
    prob = []
    for k in range(K+1):
        row = [sum((-1)**t * comb(k, t)*comb(K-k, v-t)
                   for t in range(max(0, k+v-K), min(k, v)+1))
               for v in range(K+1)]
        parts = [z * (c*sqrt(comb(K, k))/2**K) for z, c in zip(waves, row)]
        prob.append(fsum(z.real for z in parts)**2 + fsum(z.imag for z in parts)**2)
    assert abs(fsum(prob)-1) < 1e-11
    return prob


def predicates(a, k):
    """Number j of active detectors given k flipped probe slots."""
    counts = []
    for j in range(N+1):
        if j > k:
            counts.append(0)
        elif a == 2:
            counts.append(comb(N, j)*comb(2*N, k-j))
        else:
            other = sum(comb(N-j, t)*comb(N, k-j-2*t)
                        for t in range(min(N-j, (k-j)//2)+1))
            counts.append(comb(N, j)*2**j*other)
    assert sum(counts) == comb(M, k)
    return [c/sum(counts) for c in counts]


def simulate():
    print("Unmollified limiting pulse, finite occupation simulation")
    mat = [flips(j, d/N) for j in range(N+1)]
    after_one = [fsum(p*l/N for l, p in enumerate(row)) for row in mat]
    after_two = [fsum(p*after_one[l] for l, p in enumerate(row)) for row in mat]
    results = []
    for a in (1, 2):
        prob = flips(M, a*eta/M)
        single = fsum(p*k/M for k, p in enumerate(prob))
        pp = single if a == 2 else fsum(p*2*k*(M-k)/(M*(M-1))
                                       for k, p in enumerate(prob))
        cond = [predicates(a, k) for k in range(M+1)]
        active = [fsum(p*row[j] for p, row in zip(prob, cond)) for j in range(N+1)]
        assert abs(fsum(j*p/N for j, p in enumerate(active))-pp) < 1e-11
        q = fsum(p*u for p, u in zip(active, after_two))
        assert abs(q-pp) < 3.34e-7
        results.append(q)
        print(f"a={a} one toggle={single:.9f}, predicate={pp:.9f}, stored={q:.9f}")
    score = results[1]-2*results[0]
    assert score > .99948
    print(f"Root S={score:.9f}. Nominal mean q1=1/2 q2=1 S=0")


if __name__ == "__main__":
    certify()
    simulate()
