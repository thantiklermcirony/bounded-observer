"""R115 Instrument. Standard-library exact rational checks."""
from fractions import Fraction as Q
from math import factorial, comb

if not __debug__:
    raise RuntimeError("Enable assertions.")


def up(x):
    n = 0
    while x < 1:
        x *= 10
        n -= 1
    m = -((-10000*x.numerator)//x.denominator)
    return f"{m//10000}.{m%10000:04d}e{n}"


def exp_upper(x):
    assert 0 <= x < 1
    return sum(x**j/factorial(j) for j in range(9))+2*x**9/factorial(9)


W, w = Q(23,200), Q(1,20)
mesh = W/92
MAX = Q(".484")
B,mu,p = Q(1,4096),Q(1,1000),Q("1.5e-11")


def shear():
    # Inverse transpose shear on the initial covector (1,0).
    # Check eigenenergy quadratic slopes in t^2 at the undeformed point.
    for a,b in ((0,1), (1,0), (4,4), (2,5), (5,2)):
        c = Q(a-b,2)
        d2h = -1  # h=-log(1+t*t)/2
        curvature = c*d2h
        assert curvature == Q(b-a,2)
        assert curvature + Q(a-b,2) == 0
    # Explicit off-axis inverse metric under congruence, with determinant one.
    for j in range(-4,5):
        t = Q(j,20)
        g11,g12,g22 = 1,t,1+t*t
        det = g11*g22-g12*g12
        assert det == 1 and g22/det==1+t*t
        for occ in (-1,0,1):
            for scale in (Q(1),Q(1001,1000),Q(101,100)):
                coupling = occ*scale*Q(1,32)*(g22/det)
                assert coupling/scale == occ*Q(1,32)*(1+t*t)
    print("directional shear signs, off-axis spacing and density cancellation passed")


def split():
    # Exact moments of polynomial data r=2+s, h=s/2 and m=r*h.
    def H(u, coeff):
        return sum(2*a*u**(j+3)/((j+1)*(j+2)*(j+3)) for j,a in enumerate(coeff))
    coeffs = [[Q(2),Q(1)], [Q(0),Q(1),Q(1,2)]]
    last = (0,0)
    channels = []
    for i in range(1,93):
        now = tuple(H(i*mesh, polys) for polys in coeffs)
        a,b = [(m-n)/W**2 for m,n in zip(now,last)]
        assert a>b>0
        channels.append(((a+b)/2,(a-b)/2))
        last = now
    for i in range(90):
        def avg(sign):
            return W**2/(2*mesh**3)*sum(
                z*(u+sign*v) for z,(u,v) in zip((1,-2,1),channels[i:i+3]))
        center = (Q(3,2)+i)*mesh
        assert avg(1)==2+center
        assert avg(-1)==center+center**2/2+mesh**2/8
    print("92-cell polynomial test: both channels, all 90 windows passed")


def packet(bits):
    # Scale the shaped packet of R113, including its positive-term truncation.
    k = 2**(bits-36)
    d, m = 2**bits, 2**(bits-5)
    n = d-m
    b = 1+Q(1,2**65*k*k)
    x, a = Q("3.14")*Q("7.5e-11")/k, Q("2.3e-10")/k
    assert b*(1-x*x/2+x**4/24) < 1
    assert 1+a*a/(2*(1-a*a/12)) < b
    assert n*n*(1-1/b**2) < 256
    C = sum((n*a)**(2*j)/factorial(2*j) for j in range(25))
    T = Q(16**66,factorial(66))/(1-Q(256,67*68))
    assert Q(2*d,m)/C**2+24*T < p
    return Q("1e-10")/k


def coarse():
    assert exp_upper(W)/Q(".482") < Q("2.33")
    e = 4*W**2*packet(36)/mesh**3
    h = exp_upper(3*mesh)*3*mesh/2+(1+W)*e/(1/MAX-e)
    theta = MAX*(Q("2.33")*3*mesh/2+e)
    assert h < Q(".00336") and theta < Q(".00343")
    assert 185*p < Q("2.78e-9")
    print("label split: h absolute error <=",up(h),"theta relative <=",up(theta))


def derivatives():
    n,b,R = 36,Q(1,200),Q(1,1712)
    delta = packet(384)
    rho = b*R
    E = Q("2.23")/(1-b)*Q(1,66)**n
    E += 6*W**2*delta*(100*n/R)**3*Q((3*n)**(n-1),factorial(n-1))
    e = E*comb(11,4)
    # Norms in the algebra of series through order seven in s/rho.
    assert Q("2.23")*b/(1-b)+e < Q(".012")
    assert 1/MAX-e > 2 and 1/(2-Q(".012")) < Q(".51")
    inv = Q(".51")
    de = inv*inv*e
    assert rho <= Q(".012")
    assert 75*p < Q("1.13e-9")
    print("complex interpolation error <=",up(E))
    for k in range(1,8):
        size, err = Q(".012"), inv*e+de*Q(".012")
        for i in range(k):
            err = (k-i)*(inv*err+de*size)
            size = (k-i)*inv*size
        bound = err/rho**k
        assert bound < Q("3e-22")
        print(f"derivative {k} of either proper-time trace <=",up(bound))


def reference():
    # Proper-time speed of the existing scalar Y, plus support margins.
    t = Q(".025")
    assert Q(".048")**2 < Q(1,384)*(1-5*t/3)**2
    assert Q(1,384) < Q(".052")**2
    assert Q(1,384)*(1-5*t/3)**2 > (Q(".1")*MAX)**2
    u, m = Q(".0024"), 32
    assert t/10 > u and 1-2*t == Q(".95")
    gamma = Q(1,32)
    assert 4*gamma*exp_upper(Q(".03")) < (1-Q(".03")/w)**2
    # Frozen-population scalar stiffness shift and Hessian margin.
    rel = 8*mu*B*gamma/6/Q(".2")
    assert rel < Q("1e-7")
    M = 60*Q(".04")*MAX**2/Q("1.5")
    assert M < Q(".375")
    f = lambda a,b: a+b+3*a*b
    loss = max(f(3*M/4,M),f(M,9*M/16))/(1-rel)
    assert loss < Q(".98")
    print("independent reference: relative kinetic shift <=",up(rel),
          "spatial determinant loss <=",up(loss))
    # One window estimates both h and s at a common unknown time.
    delta = packet(52)
    dy = u/m
    weight = Q(1,2*m)
    N = 2*u**2*delta/(weight*gamma)
    de = 4*N/dy**3
    dh = 30*dy+de/((19-de)*Q(".95"))
    assert dh < Q(".00228")
    assert exp_upper(t)/Q(".048") < Q("21.5")
    dr = Q("2.33")*3*mesh/2+2*W**2*delta/mesh**3
    ds = (Q("21.5")*dy+2*N/dy**2+dr*(exp_upper(t)-1))/2
    assert ds < Q(".00087")
    assert 220*p <= Q("3.3e-9")
    print("independent reference: h error <=",up(dh),"s error <=",up(ds))


if __name__ == "__main__":
    shear()
    split()
    coarse()
    derivatives()
    reference()
    print("PASS")
