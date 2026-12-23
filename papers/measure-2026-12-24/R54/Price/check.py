"""Rational certificates for sequential Gaussian cost. Run with plain Python 3."""
from fractions import Fraction as F
from math import exp, factorial, log, pi, sin, tan

GA0, GA1, GB0, GB1, L, H = 34299, 34301, 9392, 9394, 614, 615
G0, G1 = F(L**2, 4*GA1*GB1), F(H**2, 4*GA0*GB0)
S = 10**26


def interval(lo, hi, digits):
    """Closed decimal enclosure obtained by rounding exact endpoints outwards."""
    assert 0 <= lo <= hi
    m = 10**digits
    def show(i):
        return f"{i//m}.{i%m:0{digits}d}"
    return "[" + show(lo*m//1) + ", " + show(-((-hi*m)//1)) + "]"


def trig(x, parity):
    # For 0 < x < 2 the alternating tail from index 14 decreases.
    assert 0 < x < 2 and parity in (0, 1)
    def term(j):
        return (-1)**j * x**(2*j+parity) / factorial(2*j+parity)
    hi = sum(term(j) for j in range(15))
    return hi + term(15), hi


def discount(a):
    assert 0 < a < 1
    hi = sum((-a)**j / factorial(j) for j in range(23))
    return hi - a**23/factorial(23), hi


def one(x):
    s0, s1 = trig(x, 1)
    c0, c1 = trig(x, 0)
    assert 0 < s0 <= s1 and 0 < c0 <= c1  # 0 < x < pi/2
    u0 = F((x*c0/(2*s1))*S//1, S)
    u1 = F(-((-x*c1/(2*s0))*S//1), S)
    assert 0 < u0 <= u1 < F(1, 2)
    return u0, u1, s0*discount(u1)[0], s1*discount(u0)[1]


def guess(x):
    # Floats propose brackets. Only exact inequalities certify them.
    den = 10**13
    num = round(x*den)
    return F(num-2, den), F(num+2, den)


def known(r):
    a, b = 0., pi/2
    for _ in range(60):
        x = (a+b)/2
        if sin(x)*exp(-x/(2*tan(x))) < float(r):
            a = x
        else:
            b = x
    x0, x1 = guess(x)
    _, u1, _, y0 = one(x0)
    u0, _, y1, _ = one(x1)
    assert x0 < x1 and u0 < u1 and y0 < r < y1
    return x0, x1, u0, u1, x0*x0/(4*u1), x1*x1/(4*u0)


def robust(r):
    xc = pi*L/(H+L)
    x0, x1 = guess(xc)
    assert trig(x0*(H+L)/(2*L), 0)[0] > 0
    assert trig(x1*(H+L)/(2*L), 0)[1] < 0
    _, _, r0, _ = one(x0)
    _, _, _, r1 = one(x1)
    t0, t1 = trig(x0, 1)[0], trig(x1, 1)[1]
    print("robust transition and ceiling in success",
          interval((1+r0)/2, (1+r1)/2, 12),
          interval((1+t0)/2, (1+t1)/2, 12))
    assert r1 < r < t0
    u0, u1 = guess(log(sin(xc)/float(r)))
    assert t1*discount(u1)[1] < r < t0*discount(u0)[0]
    p0, p1 = x0*x0/(4*u1), x1*x1/(4*u0)
    print("robust worst-case minimum at .99952", interval(p0/G0, p1/G0, 4))
    print("current/robust minimum worst-case ratio",
          interval(F(46, 3)**2*GB1*G0/p1, F(46, 3)**2*GB1*G0/p0, 9))
    for a, b in [(F(1, 6000), F(46, 3)), (F("0.00016726372"), F("15.2825646"))]:
        low = min(trig(a*b*m, 1)[0] for m in [L, H])*discount(a*a*GA1)[0]
        assert low > r and b*b*GB1 > p0/G0
        print("a, b", a, b, "success lower bound",
              interval((1+low)/2, (1+low)/2, 14).split(",")[0][1:],
              "worst-case cost", interval(b*b*GB1, b*b*GB1, 5))


def main():
    if not __debug__:
        raise RuntimeError("Re-enable Python assertions to run the certificate")
    print("gamma^2", interval(G0, G1, 12), "price multiplier", interval(1/G1, 1/G0, 6))
    print("success | x | optimal receiver exponent | normalized price | sender exponent")
    for s in [".75", ".90", ".95", ".99", ".999", ".99952", ".9999", ".99999"]:
        r = 2*F(s)-1
        x0, x1, u0, u1, p0, p1 = known(r)
        print(s, interval(x0, x1, 11), interval(u0, u1, 11),
              interval(p0, p1, 7), interval(p0/G1, p1/G0, 3), sep=" | ")
        if s == ".99952":
            q0 = F(46, 3)**2*L**2/(4*GA1*p1)
            q1 = F(46, 3)**2*H**2/(4*GA0*p0)
            assert 1 < q0 < q1 < F(101, 100)
            print("current/instance minimum ratio", interval(q0, q1, 9))
    robust(2*F(".99952")-1)
    print("All rational inequalities passed.")


if __name__ == "__main__":
    main()
