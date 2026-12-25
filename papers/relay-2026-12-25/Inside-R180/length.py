"""Outward integer enclosures for the circumference response in Length.md.
No floating point. Run with ordinary Python 3 and assertions enabled.
"""
from fractions import Fraction as F
from math import isqrt

UNIT = 10**42


def ceildiv(a, b):
    return (a+b-1)//b


class I:
    """Interval of nonnegative numbers [lo,hi] / UNIT."""
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi):
        assert 0 <= lo <= hi
        self.lo, self.hi = lo, hi

    def __add__(self, other):
        return I(self.lo+other.lo, self.hi+other.hi)

    def __mul__(self, other):
        return I(self.lo*other.lo//UNIT, ceildiv(self.hi*other.hi, UNIT))

    def __truediv__(self, other):
        assert other.lo > 0
        return I(self.lo*UNIT//other.hi, ceildiv(self.hi*UNIT, other.lo))

    def sqrt(self):
        return I(isqrt(self.lo*UNIT), isqrt(self.hi*UNIT)+1)

    def square(self):
        return self*self

    def complement(self):
        assert self.hi < UNIT
        return I(UNIT-self.hi, UNIT-self.lo)

    def text(self, digits=10):
        d = 10**digits
        def write(n):
            a, b = divmod(n, d)
            return f"{a}.{b:0{digits}d}"
        return "["+write(self.lo*d//UNIT)+", "+write(ceildiv(self.hi*d, UNIT))+"]"


def num(a, b=1):
    return I(a*UNIT//b, ceildiv(a*UNIT, b))


ZERO, ONE, TWO = num(0), num(1), num(2)


def bounds(q):
    return num(q.numerator, q.denominator)


def atan_bounds(q):
    # Alternating series for atan(1/q), stopping on a negative term.
    v = sum(F((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(32))
    return v, v+F(1, 65*q**65)


def get_pi():
    a, b = atan_bounds(5)
    c, d = atan_bounds(239)
    # Machin formula, tan(4 atan(1/5)) = 120/119.
    assert (F(120, 119)-F(1, 239))/(1+F(120, 119*239)) == 1
    return I(bounds(16*a-4*d).lo, bounds(16*b-4*c).hi)


PI = get_pi()


def decay(z):
    """Enclose exp(-z) using (1-z/r)^r and (1+z/r)^(-r)."""
    if z.lo >= 100*UNIT:
        return I(0, ceildiv(UNIT, 2**100))
    bits = 64
    assert z.hi < UNIT*(1 << bits)
    lo = UNIT-ceildiv(z.hi, 1 << bits)
    hi = ceildiv(UNIT*UNIT, UNIT+(z.lo >> bits))
    for _ in range(bits):
        lo = lo*lo//UNIT
        hi = ceildiv(hi*hi, UNIT)
    return I(lo, hi)


# Index zero is the point and has no travel time, speed or spring.
travel = (ZERO, num(3, 4), ONE, num(5, 4))
speed = (ZERO, num(3, 4), num(2, 3), num(4, 5))
spring = (ZERO, num(2, 3), num(3, 4), num(5, 6))
mass2 = (ONE, num(3, 4).square(), num(5, 4).square(), num(4, 3).square())


def periodic(t2, m2, length_time, c):
    w = (t2+m2).sqrt()
    r = decay(length_time*w)
    return (ONE+r)/(TWO*c*w*r.complement())


def narrowed_amplitude(D, j, s0):
    """Positive ratio R_j(s) with travel time T changed to 3T/2."""
    assert 1 <= j <= D <= 3
    s = num(s0)
    s2, T = s.square(), travel[j]
    Tp = T*num(3, 2)
    coeff = ONE
    step = [ZERO]
    for i in range(1, j):
        coeff = coeff*(TWO*PI*T/s).sqrt()/travel[i]
        step.append(TWO*PI/travel[i])

    # Outer lattice box and analytic bound on its complement.
    N = 0
    tail = ZERO
    if j >= 2:
        assert j in (2, 3)
        hmin = min(step[1:], key=lambda u: u.lo)
        while True:
            N += 1
            gap2 = (hmin*num(N)).square()
            w = (s2+gap2).sqrt()
            phi = T*gap2/(w+s)
            if phi.lo >= 36*UNIT:
                break
        beta = T*hmin.square()*num(N)/w
        q = decay(beta)
        geom = q/q.complement()
        shells = TWO*geom if j == 2 else num(8)*geom*(num(N)+ONE/q.complement())
        tail = coeff*decay(phi)*shells/(decay(T*s).complement()*decay(Tp*s).complement())

    def base_image(extra, mu):
        # exp[-T(sqrt(s^2+extra+mu)-s)] via a positive quotient.
        w = (s2+extra+mu).sqrt()
        r = decay(T*w)
        rp = decay(Tp*w)
        numerator = decay(T*(extra+mu)/(w+s))*decay(T*w/TWO).complement()
        return (s/w)*numerator/(r.complement()*rp.complement())

    def row(i, extra):
        t2 = s2+extra
        add = spring[i+1] if i < D else ZERO

        def spring_denominator(Ti):
            # Complete Fourier sum sandwiched by two known masses.
            low = periodic(t2, mass2[i]+add, Ti, speed[i])
            high = periodic(t2, mass2[i], Ti, speed[i]) if i < D else low
            S = I(low.lo, high.hi)
            factor = ONE+spring[i]*S
            if i == 1:
                return factor
            return ((t2+mass2[i-1])*factor+spring[i])/s2

        short = spring_denominator(travel[i])
        long = spring_denominator(Tp) if i == j else short
        if i == j:
            # Jensen on the remaining point spectral measure for the lower
            # image bound, support floor for the upper.
            low = base_image(extra, mass2[j]+add)
            floor = min(mass2[j:D+1], key=lambda m: m.lo)
            high = base_image(extra, floor) if j < D else low
            value = I(low.lo, high.hi)
        else:
            value = row(i+1, extra)
            for n in range(1, N+1):
                value = value+TWO*row(i+1, extra+(step[i]*num(n)).square())
        return value/(short*long)

    finite = coeff*row(1, ZERO)
    return I(finite.lo, finite.hi+tail.hi), N, tail


def algebra():
    # Independent finite rational check of the positive difference recursion
    # on small Fourier boxes. At the last interface use two dummy positive
    # rational traces. This tests the propagation separately from the image.
    for j in (1, 2, 3):
        def check(i, t2):
            k, L = F(i+2, i+3), F(i+1, i+4)
            base = t2+F(2*i-1, 5)
            if i == j:
                a, b = 1/(t2+1), 1/(t2+2)
                change = 1/((t2+1)*(t2+2))
            else:
                vals = [check(i+1, t2+F(n*n*(i+1), 2)) for n in range(-2, 3)]
                a = sum(1/x for x, y, d in vals)/L
                b = sum(1/y for x, y, d in vals)/L
                change = sum(d/(x*y) for x, y, d in vals)/L
            assert a-b == change > 0
            x, y = base+k/(1+k*a), base+k/(1+k*b)
            d = k*k*change/((1+k*a)*(1+k*b))
            assert y-x == d > 0
            return x, y, d
        check(1, F(13, 7))
    print("Positive propagation equals independent rational finite sums at depths 1, 2, 3.")


def main():
    algebra()
    print("R = (f_long - f_short) s^(1+7(j-1)/2) exp(sT) / A_j")
    print("D  j   s     N   outward interval for R")
    for D, j in ((1, 1), (2, 2), (3, 3), (3, 1), (3, 2)):
        last = None
        for s in (16, 64, 256, 1024, 4096):
            ratio, N, tail = narrowed_amplitude(D, j, s)
            assert tail.hi * 10**12 < UNIT
            assert ratio.lo > 0 and ratio.hi < UNIT
            if last is not None:
                assert last.hi < ratio.lo
            last = ratio
            print(f"{D}  {j}  {s:4d}  {N:3d}  {ratio.text()}")
        assert ratio.lo*100 > 99*UNIT
        if D == j:
            r = j-1
            T = travel[j]
            first = T*mass2[j]/TWO + num(r*(7*r+10), 8)/T
            for i in range(1, j+1):
                first = first+spring[i]/speed[i]
            scaled = ratio.complement()*num(s)
            assert 0 < first.lo-scaled.hi
            assert 1000*(first.hi-scaled.lo) < 13*UNIT
            print("  s(1-R) at 4096:", scaled.text(8), "first coefficient:", first.text(8))
    print("All omitted outer lattice contributions to R are below 1e-12.")
    print("All five ratios are in (0.99,1) at s=4096. Convergence uses the written proof.")


if __name__ == "__main__":
    main()
