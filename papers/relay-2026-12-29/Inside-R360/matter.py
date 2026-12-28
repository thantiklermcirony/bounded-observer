"""R360. Rational certificates for matter and degree. Standard library only."""
from fractions import Fraction as F
from math import isqrt


def low(x):
    # Lower bound on the square root, certified by integer squares.
    scale = 10**8
    x = F(x)
    n = isqrt((x.numerator*scale**2)//x.denominator)
    assert F(n,scale)**2 <= x < F(n+1,scale)**2
    return F(n,scale)


def high(x):
    return low(x) + F(1,10**8)


def wheel_upper(d):
    rim = {3:F(1), 4:2/low(3)+1/low(5),
           5:2/low((7-high(5))/2)+2/low((7+low(5))/2)}[d]
    cycle = {3:2*high(3), 4:2*(1+high(2)), 5:2*high(5+2*high(5))}[d]
    return (high(d)/4+(high(d+1)+rim)/8
            +high(F(71,10))*(d*high(3)/12+cycle/8))


def base_lower(d):
    return d*low(F(71,10))/4 + d/(4*high(d+1))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required.")
    for k, cap in [(4,3116), (5,4127), (6,5117)]:
        u = F(cap,1000)
        a = wheel_upper(k-1)
        b = base_lower(k)+k/(4*high(k+1))
        c = base_lower(k+1)-u
        beta = 1/(16*(k+1)*low(k+1))
        assert a < u < b and c > F(15,100)
        assert beta < F(6,1000) and 7*beta < F(15,100)
        print(f"k={k}. Low degree upper {float(a):.7f}, baseline {float(b):.7f}, "
              f"next surplus {float(c):.7f}, penalty {float(beta):.7f}.")
    for r, cutoff in [(F(1,2),20711), (F(7,10),13800)]:
        v = high(25*r*r+5*(1+r*r))/r-5
        assert v < F(cutoff,10000)
        print(f"Wilson r={float(r):.1f}. Sufficient variance ratio > {cutoff/10000:.4f}.")
