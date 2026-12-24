"""Replay of the one-photon mirror. Python standard library only."""
from fractions import Fraction as R
from itertools import combinations
from math import cos, exp, fsum, isclose, log


def close(x, y, r=3e-11, a=1e-15):
    assert isclose(x, y, rel_tol=r, abs_tol=a), (x, y)


# Positive nodes and weights of the 8-point Gauss-Legendre rule.
GL8 = (
    (0.1834346424956498, 0.3626837833783620),
    (0.5255324099163290, 0.3137066458778873),
    (0.7966664774136267, 0.2223810344533745),
    (0.9602898564975363, 0.1012285362903763),
)


def integrate(fn, lo, hi, pieces=1):
    h = (hi-lo)/(2*pieces)
    return h*fsum(w*fn(lo+h*(2*i+1+sign*x))
                  for i in range(pieces) for x, w in GL8 for sign in (-1, 1))


def endpoint(M, m):
    return (M*M-m*m)/(2*M)


def partner(E, M, m):
    return (endpoint(M, m)-E)/(1-2*E/M)


def pair_line(pair):
    E, F = pair
    return E+F, E*F


def recover(first, second):
    p, q = pair_line(first)
    p2, q2 = pair_line(second)
    M = 2*(q2-q)/(p2-p)
    u = p-2*q/M
    return M, M*(M-2*u)


def exact_tests():
    n = 0
    for r in (R(1, 20), R(1, 4), R(2, 5), R(9, 10), R(999, 1000)):
        for scale in (R(1), R(7, 23)):
            M, m = 5*scale, 5*scale*r
            u, c = endpoint(M, m), (M-m)/2
            pairs = []
            for i in range(1, 18):
                E = c*i/17
                T = partner(E, M, m)
                assert 0 < E <= c <= T < u
                assert partner(T, M, m) == E
                assert (M-2*E)*(M-2*T) == m*m
                assert 4*E*T == 2*M*(E+T-u) <= 4*c*c
                assert 4*c*c-4*E*T == 4*M*(E-c)**2/(M-2*E)
                pairs.append((E, T))
            for a, b in combinations(pairs, 2):
                assert recover(a, b) == (M, m*m)
                n += 1
    print(f"PASS {n} exact two-level mass inversions, including common energy rescaling")


def marginal(E, M, m, weight, pieces=1):
    u = endpoint(M, m)
    return integrate(lambda F: weight(E, F, 2*M*(E+F-u)),
                     u-E, partner(E, M, m), pieces)


def profile_tests():
    n = 0
    for M, m in ((5., 1.), (3., 1.75), (2., 1.8)):
        c = (M-m)/2
        L = 4*c*c
        u = endpoint(M, m)
        for kind in range(3):
            def W(s):
                t = s/L
                if kind == 0:
                    return 1.
                return t*t if kind == 1 else t*t*(1.25+cos(19*t))*exp(2*t)

            def H(E):
                return marginal(E, M, m, lambda e, f, s: W(s), 6)

            top = H(c)
            prev = 0.
            for i in range(1, 21):
                E = i*c/20
                T = partner(E, M, m)
                # Check the opening-angle boundary independently of the density.
                close((M-E-T)**2-(E-T)**2, m*m)
                close((M-u)**2-u*u, m*m)
                observed = H(E)
                assert observed > prev
                prev = observed
                close(observed/top, H(T)/top)
                close(observed/top, integrate(W, 0., 4*E*T, 9)/(2*M*top))
                n += 1
            # Work with the linear-energy density, including its Jacobian.
            # A log-coordinate sign test at fixed |x| counts a random photon.
            for i in range(1, 11):
                x = log(M/m)*i/11
                def density(a):
                    return (m/2)*exp(a)*H((M-m*exp(a))/2)
                plus, minus = density(x), density(-x)
                close(plus/(plus+minus), 1/(1+exp(-2*x)))
            norm = integrate(H, 0., u, 128)
            weighted = integrate(lambda E: H(E)*(m/(M-2*E))**2, 0., u, 128)
            close(weighted/norm, 1.)
    print(f"PASS {n} direct energy integrals, including a rapidly varying invariant weight")
    print("PASS 90 conditional side ratios and 9 inverse-square moments")


def counterexamples():
    M, m, xi = 1., .4, 20.
    c, L = (M-m)/2, (M-m)**2

    def broken(E):
        return marginal(E, M, m, lambda e, f, s: s*s*(1+xi*((e-f)/M)**2)**2)

    h = 1.e-6
    slope = (broken(c+h)-broken(c-h))/(2*h)
    expected = (2*xi/M**4)*(L**4/12 + xi*L**6/(240*M*M))
    close(slope, expected, 2.e-8)
    higher = .32
    lower = partner(higher, M, m)
    assert broken(higher) > broken(c) and broken(higher) > broken(lower)
    for i in range(1, 100):
        E = c*i/100
        assert broken(partner(E, M, m)) > broken(E)
    print("PASS exchange-symmetric deformation, M=1 m=0.4 xi=20, normalization C=1")
    print(f"H'(0.30)={expected:.9f}   H(0.32)/H(0.30)={broken(higher)/broken(c):.8f}")
    print(f"T(0.32)={lower:.8f}   H(0.32)/H(T(0.32))={broken(higher)/broken(lower):.8f}")

    # A symmetric dependence on both energies invisible in the marginal.
    def hidden(e, f, t):
        v = 4*e*f-t
        de, df = 4*f-2, 4*e-2
        g = 48*v*v + 16*t*v*(de+df) + t*t*(2*de*df+8*v)
        assert abs(g) <= 128
        return t*t*(1+g/256)

    for i in range(1, 100):
        E = endpoint(M, m)*i/100
        q = 4*E*partner(E, M, m)
        close(marginal(E, M, m, hidden), q**3/(6*M))
    t = .2
    mid = (endpoint(M, m)+t/2)/2
    assert 4*(mid-.1)*(mid+.1) > t
    assert abs(hidden(mid, mid, t)-hidden(mid-.1, mid+.1, t)) > 1.e-6
    print("PASS 99 unchanged marginals with distinct joint weights at fixed invariant mass")


if __name__ == "__main__":
    exact_tests()
    profile_tests()
    counterexamples()
