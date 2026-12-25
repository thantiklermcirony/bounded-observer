"""R184 Scale.md. Rational bounds for expansion, transfer and the seven-position test."""
from fractions import Fraction as F
from math import factorial, isqrt

A = F(85,42)
B = F(17,4)
C = F(85,8)
R = F(255,32)


def log_bounds(x):
    """For rational x>=1 use log(x)=2*atanh((x-1)/(x+1))."""
    assert x >= 1
    def small(q):
        y = (q-1)/(q+1)
        assert 0 <= y <= F(1,3)
        lo = 2*sum(y**(2*j+1)/(2*j+1) for j in range(12))
        return lo, lo+2*y**25/(25*(1-y*y))
    k = 0
    x = F(x)
    while x > 2:
        k += 1
        x /= 2
    l, h = small(x)
    u, v = small(F(2))
    return l+k*u, h+k*v


def asinh_bounds(z):
    y = 1+z*z
    unit = 10**15
    l = F(isqrt(y*unit*unit//1),unit)
    h = l+F(1,unit)
    assert l*l <= y < h*h
    return log_bounds(z+l)[0], log_bounds(z+h)[1]


def ratio_bounds(r):
    x, y, z = (asinh_bounds(F(r)/a) for a in (1,A,B))
    low, high = x[0]-y[1], x[1]-y[0]
    assert 0 < low <= high
    return (x[0]-z[1])/high, (x[1]-z[0])/low, x[0]/high, x[1]/low


def phase_box(qlo,qhi,lo,hi):
    """Outward inverse of q=sin(theta)^4 on the first rising lobe."""
    def partial(t,n):
        return sum((-1)**j*t**(2*j+1)/factorial(2*j+1) for j in range(n))
    assert 0 < lo < hi < F(3,2)
    assert partial(lo,7)**4 < qlo <= qhi < partial(hi,8)**4
    return lo, hi


def pilot_test():
    # tanh/asinh reparametrization at the four marked radii.
    for a,b in zip((F(1),A,B,C),(16,8,4,2)):
        assert R/a == (F(b)-F(1,b))/2
    # Dimensionless source for the example with E=1024, J=65025.
    E,J = F(1024),F(65025)
    assert R**2 == J/E
    for a in (F(1),A,B,C):
        h2 = E/a**4+J/a**6     # H^2 / alpha
        dlog = -4*E/a**4-6*J/a**6
        p = E/(3*a**4)+J/a**6
        assert dlog == -3*(h2+p)
        assert a**6*h2 == E*a**2+J
    # The failure example gives a false success if gravity ignores J.
    assert R > 6*log_bounds(2)[1]
    # pi < 22/7 gives the first-rise calibration in all three rows.
    assert F(22,7)/6 < log_bounds(2)[0]
    assert log_bounds(B)[1] < F(3,2)
    # Conservative enclosures for q1=(7-4 sqrt(3))/16, q2=1/16.
    assert F("1.732050")**2 < 3 < F("1.732051")**2
    lo,hi = [(7-4*z)/16 for z in (F("1.732051"),F("1.732050"))]
    err = F(1,10000)
    first = phase_box(lo-err,hi+err,F(".260"),F(".264"))
    second = phase_box(F(1,16)-err,F(1,16)+err,F(".522"),F(".525"))
    low, _, _, upper_tail = ratio_bounds(12)
    assert second[1]/first[0] < low
    assert first[1]*upper_tail < F(6,5) < F(3,2)
    print("Two pilots with absolute errors <= 1/10000")
    print("Slow program: r < 12, limiting phase < 6/5, no certain endpoint.")
    first = phase_box(F(1,16)-err,F(1,16)+err,F(".523"),F(".525"))
    second = phase_box(F(9,16)-err,F(9,16)+err,F("1.046"),F("1.049"))
    _, high, lower_tail, _ = ratio_bounds(6)
    assert second[0]/first[1] > high
    assert first[0]*lower_tail > F(19,10) > F(11,7)
    print("Fast program: r > 6, limiting phase > 19/10, certain endpoint attainable.")
    print("Gravity and pressure coefficients checked. Omitting J misclassifies the slow program.")


def markers(sign):
    # Sector eigenvalues are tabulated in units of g/4.
    # Computing monic determinants needs only the squared off-diagonal entries.
    diag = [21,21,21+3*sign,21+9*sign]
    def vanishes(k,x):
        p,q = 1,x-diag[0]
        for i,b2 in enumerate((21,40,192)[:k-1], start=1):
            q,p = (x-diag[i])*q-b2*p,q
        return q == 0
    even = [x for x in range(0,43) if vanishes(4,x)]
    odd = [x for x in range(0,43) if vanishes(3,x)]
    assert len(even) == 4 and len(odd) == 3
    assert all((x-even[0])%8 == 0 for x in even)
    assert all((x-even[0])%8 == 4 for x in odd)
    # Centered endpoint moments. In a diagonal similarity gauge the
    # off-diagonals are 1 and their original squared coefficient.
    w = [F(21,16),F(5,2),F(6),F(6),F(5,2),F(21,16)]
    t = [F(sign*i,4) for i in (0,0,3,9,3,0,0)]
    u = [F(1)]+[F(0)]*6
    moments = []
    for j in range(6):
        moments.append(u[0])
        u = [t[k]*u[k]+(u[k-1] if k else 0)+(w[k]*u[k+1] if k<6 else 0)
             for k in range(7)]
    assert moments[1] == 0 and moments[2] == F(21,16)
    assert moments[5] == F(315*sign,128)
    spectrum = sorted(even+odd)
    print("sign",sign,"in units g/4",spectrum,"centered fifth in units g^5",moments[5])
    return set(spectrum),moments


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    pilot_test()
    m, vm = markers(-1)
    p, vp = markers(1)
    assert not m & p and vm[:5] == vp[:5]
    assert all(x%4 == 0 for x in m) and all(x%4 == 2 for x in p)
    print("Seven-position spectra disjoint. Moments agree through four.")
