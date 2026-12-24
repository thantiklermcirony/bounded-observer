"""Exact arithmetic checks for the finite return test. Python 3.9+, standard library."""
from fractions import Fraction as Q
from math import comb, factorial, isqrt

H = 16
EPS = Q(1, 1000)
P = Q(1, H)
C = H * (1 - P)**(H - 1)
A = (1 - P)**(H // 2)


def fixed(q, digits=12, upper=False):
    """Outward decimal enclosure without floating point."""
    unit = 10**digits
    k = -((-unit*q)//1) if upper else (unit*q)//1
    s = "-" if k < 0 else ""
    return s + str(abs(k)//unit) + "." + str(abs(k) % unit).zfill(digits)


def coefficients(h, n):
    # Excess probability in the Bernstein basis of degree h.
    return [Q(0)] + [Q(comb(h, r), comb(n, r)) for r in range(1, h+1)]


def bernstein(c, p, q=None):
    # If q >= p this also bounds the value throughout [p,q] for nonnegative c.
    h = len(c)-1
    if q is None:
        q = p
    return sum(comb(h, r)*c[r]*q**r*(1-p)**(h-r) for r in range(h+1))


def maximum(c):
    # After differentiation, divide by h(1-p)^(h-1) and put x=p/(1-p).
    # The resulting polynomial starts positive, with all higher terms negative.
    h = len(c)-1
    d = [c[r+1]-c[r] for r in range(h)]
    assert c[0] == 0 and d[0] > 0 and max(d[1:]) < 0
    a, b = Q(0), Q(1)
    for _ in range(56):
        x = (a+b)/2
        if bernstein(d, x) >= 0:
            a = x
        else:
            b = x
    assert bernstein(d, a) >= 0 and bernstein(d, b) <= 0
    lo, hi = bernstein(c, a), bernstein(c, a, b)
    return a, b, lo, hi


def multiply(z, w):
    x, y = z
    a, b = w
    return x*a-y*b, x*b+y*a


def direct(h, m, t):
    # Sum |E[z^K 1_{N=j}]|^2/P(N=j) by sectors at rational tan(theta/2).
    z = ((1-t*t)/(1+t*t), 2*t/(1+t*t))
    powers = [(Q(1), Q(0))]
    for k in range(h):
        powers.append(multiply(powers[-1], z))
    total = Q(0)
    for j in range(h+m+1):
        re = im = Q(0)
        for k in range(max(0, j-m), min(h, j)+1):
            w = comb(h, k)*comb(m, j-k)
            re += w*powers[k][0]
            im += w*powers[k][1]
        total += (re*re+im*im)/comb(h+m, j)
    return total/2**(h+m)


def check_sectors():
    count = 0
    for h in (1, 2, 3, 8, 16):
        for m in (0, 1, 2, 7, 24):
            for t in (Q(0), Q(1, 8), Q(1, 3), Q(1), Q(5)):
                p = t*t/(1+t*t)
                expected = (1-p)**h + bernstein(coefficients(h, h+m), p)
                assert direct(h, m, t) == expected
                count += 1
    print("direct sector / Walsh identity checks:", count)


def exp_neg(x, terms):
    # Odd truncations bound exp(-x) below, even above for x in [0,1].
    assert 0 <= x <= 1
    return sum((-x)**k / factorial(k) for k in range(terms+1))


def finite_variance_certificate():
    # Suppose n = 4 Var N <= 6084.005. The covariance bound gives n > 6076.
    n_max = Q(6084005, 1000)
    assert C/EPS > 6076
    slack = EPS - C/n_max
    assert slack > 0

    # On 0 <= u <= s=1/sqrt(2), y=u/sqrt(n) has y^2 <= 1/(2*6076).
    y2 = Q(1, 2*6076)
    H0 = 1/(1-y2/2)
    L = Q(10003, 10000)
    f_ratio = H0*sum(Q(comb(16, j), 16)*(H0**2*y2/15)**((j-1)//2)
                     for j in range(1, 17, 2))
    assert f_ratio < L
    low1, low2, high = Q(77874, 10**5), Q(77880, 10**5), Q(36788, 10**5)
    assert exp_neg(L/4, 11) > low1
    assert exp_neg(Q(1, 4), 11) > low2
    assert exp_neg(Q(1), 12) < high

    print("Assume n <= 6084.005. Covariance requires n >=", fixed(C/EPS, 9))
    print("Covariance alone requires Var M >=", fixed((C/EPS-H)/4, 9))
    print("iteration   upper alpha    lower real contribution / slack")
    v = slack
    for j in range(1, 11):
        alpha = Q(isqrt((10**10 * v*n_max/C)//1)+1, 10**5)
        assert 0 < alpha < 1 and alpha**2 >= v*n_max/C
        l = low1-alpha*(1-low2)
        u = high+alpha*(1-high)
        var = (1+u)/2-l*l
        assert l > 0 and var > 0
        real = (4*A*l/n_max)**2/var
        print("%5d       %s        %s" % (j, fixed(alpha, 5), fixed(real/slack, 8)))
        v = slack-real
        if v < 0:
            break
    assert v < 0
    assert Q(7789, 100)**2 < n_max-H
    print("contradiction: n > 6084.005, Var M > 1517.00125, span > 77.89")


def binomial_threshold():
    for m in (6068, 6069):
        c = coefficients(H, H+m)
        a, b, lo, hi = maximum(c)
        print("m =", m)
        print("  p maximizing excess in [%s, %s]" %
              (fixed(a, 13), fixed(b, 13, True)))
        print("  peak excess in [%s, %s]" %
              (fixed(lo, 15), fixed(hi, 15, True)))
        if m == 6068:
            assert bernstein(c, P) > EPS and lo > EPS
        else:
            assert hi < EPS
    print("minimum number of independent unit-gap two-level systems: 6069")
    # Interpolate equal-mean energy laws with m=6068 shifted by 1 and m=6070.
    a = Q(501, 2000)
    c = [(1-a)*x + a*y for x, y in
         zip(coefficients(H, 6084), coefficients(H, 6086))]
    _, _, _, hi = maximum(c)
    assert hi < EPS
    variance = (6068+2*a)/4
    print("equal-mean interpolation: uniform upper bound", fixed(hi, 15, True))
    print("unrestricted reference: 1517.00125 <= infimum variance <=", fixed(variance, 5))


def span_bound(L):
    # Coherent amplitudes proportional to (i+1)(L-i).
    w = [(i+1)**2*(L-i)**2 for i in range(L)]
    wall = sum(w)*2**H
    scale = 10**24
    a = [0]*(H+1)
    for n in range(H+L):
        v = [comb(H, k)*w[n-k] if 0 <= n-k < L else 0 for k in range(H+1)]
        den = sum(v)*wall
        for d in range(H+1):
            num = (1 if d == 0 else 2)*sum(v[k]*v[k+d] for k in range(H-d+1))
            a[d] += num*scale//den
    err = Q((H+1)*(H+L), scale)
    c = [Q(0)]*(H+1)
    for d in range(H+1):
        for j in range(d+1):
            for r in range(H-d+1):
                c[j+r] += Q((-1)**j*comb(2*d, 2*j)*comb(H-d, r)*a[d],
                            comb(H, j+r)*scale)
    c[0] -= 1
    def bound(c, depth):
        if max(c)+err <= EPS or depth == 0 or min(c)-err > EPS:
            return max(c)+err
        left, right = [c[0]], [c[-1]]
        while len(c) > 1:
            c = [(x+y)/2 for x, y in zip(c, c[1:])]
            left.append(c[0])
            right.append(c[-1])
        return max(bound(left, depth-1), bound(right[::-1], depth-1))
    return bound(c, 12)


if __name__ == "__main__":
    check_sectors()
    finite_variance_certificate()
    binomial_threshold()
    peak = span_bound(241)
    assert 0 < peak < EPS
    print("240-step coherent ladder: uniform upper bound", fixed(peak, 15, True))
