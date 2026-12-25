"""R172. Packet resolution, energy account and coherent multiple-port protocol.

Run with Python 3.11 or later, standard library only. No random samples.
"""

from decimal import Decimal as D, localcontext, ROUND_CEILING
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, cos, expm1, log1p, pi, prod, sin


def check(condition):
    if not condition:
        raise ArithmeticError("resolution check failed")


def exact():
    ports = range(3)
    M = [[F(2, 3) - int(i == j) for j in ports] for i in ports]
    for i in ports:
        for j in ports:
            check(sum(M[i][k] * M[k][j] for k in ports) == int(i == j))
    p = [M[i][0] ** 2 for i in ports]
    pairs = list(combinations(ports, 2))
    xi = sum(p[i] * p[j] for i, j in pairs)
    beta = sum(x * (1 - x) ** 2 for x in p)
    check(xi == F(8, 27) and beta == F(88, 243))
    # For independent Poisson counts, second moment = rate + rate^2.
    for n in (F(1, 128), F(1, 2), F(1), F(7)):
        def moment(i, k):
            r = p[i] * n
            return (1, r, r + r * r)[k]
        xx = sum(prod(moment(i, (a + b).count(i)) for i in ports)
                 for a in pairs for b in pairs)
        check(xx - (xi * n * n) ** 2 == xi * n * n + beta * n**3)
        # N, N^2, N^3 and N^4 raw Poisson moments for the total energy variance.
        for r in [n] + [q*n for q in p]:
            e, delta = F(2, 5), F(17, 3)
            y, z = e-delta/2, delta/2
            second = y*y*(r+r*r) + 2*y*z*(r+3*r*r+r**3) + z*z*(r+7*r*r+6*r**3+r**4)
            var = second - (e*r+delta*r*r/2)**2
            check(var == r*(e+delta*r)**2 + delta**2*r*r/2)
    # Symmetric tensor powers restricted to collision-free configurations.
    for k in (2, 3):
        states = list(combinations(ports, k))
        def entry(a, b):
            return sum(prod(M[i][j] for i, j in zip(a, t))
                       for t in permutations(b))
        A = [[entry(a, b) for b in states] for a in states]
        if k == 2:
            check(A == [[F(2, 9) + F(i == j, 3) for j in ports] for i in ports])
            check([sum(row) for row in A] == [1, 1, 1])
        else:
            check(A == [[F(1, 9)]])
        print("S U S at N =", k, "   ", " | ".join(" ".join(map(str, r)) for r in A))
    print("Exact checks passed. xi =", xi, " beta =", beta)


def ceil_d(x):
    return int(x.to_integral_value(rounding=ROUND_CEILING))


def trials():
    # Equal priors. p=1/20 for both population and collective tests.
    p = D(1) / 20
    h = 2 * (p * (1 - p)).sqrt()
    print("Units e0 = Delta0 = mu = 1. Rates use untruncated coherent states.")
    print("1/eps    gain-only       pair click       collective   rms at click   z^(eps^-8)")
    for r in (2, 4, 8, 16, 32):
        n = D(1) / r**4
        x = D(8) / 27 * n**2
        var = x + D(88) / 243 * n**3
        z = (-8*n/9).exp() + 2*(-5*n/9).exp() - 2*(-n).exp()
        overlap = (-n).exp() * ((-n/3).exp() + 4*n/3)
        gain = ceil_d(-(2*p).ln() * 9/(8*n))
        clicks = ceil_d((2*p).ln()/z.ln())
        collective = ceil_d(h.ln()/overlap.ln())
        check(z**clicks <= 2*p < z**(clicks-1))
        check(overlap**collective <= h < overlap**(collective-1))
        check(gain < collective <= clicks)
        check(abs((1-z) / x - 1) < n)
        check(abs((1-overlap) / (4*n*n/9) - 1) < n)
        # Probability of no split on m=r^8 reverse targets with reserve < Delta.
        reserve = z**(r**8)
        check(abs(reserve - (-D(8)/27).exp()) < n)
        rms = (var / clicks).sqrt() / x
        print(f"{r:5} {gain:12} {clicks:16} {collective:16} {rms:14.8f} {reserve:12.8f}")
    print("Limiting z^(eps^-8) =", format((-D(8)/27).exp(), ".10f"))
    print("Reverse test without number conservation, mean battery 1, m = 1024 eps^-8.")
    for r in (2, 4, 8, 16, 32):
        n, e, delta = D(1) / r**4, D(r), D(r**5)
        def variance(rate):
            return rate*(e+delta*rate)**2 + delta**2*rate**2/2
        va, vt = variance(n/9) + 2*variance(4*n/9), variance(n)
        d, m = D(8)/27 * delta * n**2, 1024*r**8
        dist = 1 - (16*va+4*vt)/(m*d*d) - 4/(m*d)
        check(D(".90") < dist < 1)
        print(f"1/eps = {r:2}, distance at least {dist:.8f}")
    print("Reverse marginal distance / n, zero reserve.")
    xi = D(8)/27
    q = (1 - 2*xi).sqrt()
    limit = (1-q)/D(2).sqrt()
    print("1/eps     lower   dephased    plain V")
    for r in (2, 4, 8, 16, 32, 64):
        n, e, delta = D(1)/r**4, D(r), D(r**5)
        incoming = e*n + delta*q*q*n*n/2
        a, b = (-n).exp()*n.sqrt(), (-n).exp()*n/D(2).sqrt()
        lower, upper = D(0), n
        for _ in range(130):
            x = (lower+upper)/2
            need = e*max(0, a-x)**2 + delta*max(0, b-x)**2
            if need > incoming:
                lower = x
            else:
                upper = x
        w = (-n).exp()*xi*n*n
        s = (-n).exp() * ((-n/3).exp() + 4*n/3)
        overlap = s + (-n).exp()*(q - D(1)/9)*n*n/2
        dist = (w + ((2-w)**2 - 4*overlap**2).sqrt())/2
        plain = (1-s*s).sqrt()
        check(0 < lower < dist < plain)
        check(abs(dist/n-limit) < n*2 and abs(lower/n-limit) < n.sqrt()*2)
        print(f"{r:5} {lower/n:9.6f} {dist/n:10.6f} {plain/n:10.6f}")
    print("Sharp limiting coefficient", format(limit, ".10f"))
    n = D(1)/64**4
    w = (-n).exp()*xi*n*n
    for k in range(1, 11):
        def phase(j):
            return (-1)**comb(j, 2)
        marginal = sum(comb(k, j)*w**j*(1-w)**(k-j)*phase(j)*phase(j+1)
                       for j in range(k+1))
        check(abs(marginal - (1-2*w)**k) < D("1e-69"))
    print("Closed joint gate at 1/eps = 64. Distance to dephased marginal / n.")
    for factor in (1, 10, 100):
        m = factor * 64**8
        error = (w*(1-w)).sqrt() * (1-2*w)**(m-1) / n
        check(error < D("0.31") and (factor < 100 or error < D("1e-25")))
        print(f"m * n^2 = {factor:3}  {error:.8E}")


def blocks():
    # Keep only the live reference and signal amplitudes.
    # The complementary norm goes to fresh orthogonal records at each call.
    lam = 5 / 9
    print("Two-port protocol. Peak expected query energy divided by eps^3.")
    print("1/eps   L       b           calls    peak U    peak V  false V    miss V")
    for r in (2, 4, 8, 16, 32):
        L, rho, b = 4*r*r, 1/r**4, 4*r**4
        theta = pi/(2*L)
        c, s = cos(theta), sin(theta)
        peaks, clicks = [], []
        for gate in (lam, 1.):
            ref, signal, lost, peak = 1., 0., 0., 0.
            for _ in range(L):
                ref, signal = c*ref - s*signal, s*ref + c*signal
                if gate == lam:
                    check(abs(signal) <= theta/(1-lam))
                # Column |110> has two-particle collision probability 16/27.
                bunched = 16/27 if gate == lam else 0.
                peak = max(peak, rho * signal**2 * (2*r + bunched*r**5) * r**3)
                lost += (1-gate**2) * signal**2
                signal *= gate
                check(abs(ref*ref + signal*signal + lost - 1) < 1e-11)
            check(peak <= 2 + 1e-11)
            peaks.append(peak)
            clicks.append(-expm1(b*log1p(-rho * signal**2)))
        false, miss = clicks[0], 1-clicks[1]
        check(miss < .019 and false < .061)
        check(b*L == 16*r**6)
        print(f"{r:5} {L:4} {b:7} {b*L:15} {peaks[0]:9.6f} {peaks[1]:9.6f}"
              f" {false:9.6f} {miss:9.6f}")


if __name__ == "__main__":
    exact()
    with localcontext() as ctx:
        ctx.prec = 75
        trials()
    blocks()
