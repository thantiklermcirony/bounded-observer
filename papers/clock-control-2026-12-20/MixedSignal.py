"""MixedSignal.md. Rational enclosures, plus a radial integral. Stdlib."""
from fractions import Fraction as F
from math import sin, pi, comb, sqrt, fsum, factorial


def certify():
    def atan(n):
        a = [F((-1)**i, (2*i+1)*n**(2*i+1)) for i in range(12)]
        return sum(a), sum(a[:-1])
    a, b = atan(5)
    c, d = atan(239)
    lo, hi = F(314159265, 10**8), F(314159266, 10**8)
    assert lo < 16*a-4*d < 16*b-4*c < hi
    l, h = F(17724538, 10**7), F(17724539, 10**7)
    assert l*l < lo < hi < h*h
    w, T, L = 2*hi, F(5, 4), F(1, 10**15)
    k = L**2/100
    P, X, D, Y = 1400000, 1800000, 750000000, 10**9
    assert T*(D+3*P) < 10**9
    assert (1+T*w)*(D+3*P) < 10**10
    assert 10**10+w*(D+Y)/L < 2*10**25
    assert (D+Y)/L < 2*10**24 and w*w*X/L < 10**23
    mass = 3*k*(10**23+10**10)
    mix = 3*(F(2, 6)+F(1, 2))+2
    assert mix < 5 and mass < F(1, 10**8)
    force = 6*k*(2*10**25)*2+5*L*10**10
    assert force < F(6, 10**5)
    err = T*F(1, 10**8)+(2+T)*F(6, 10**5)
    assert err < F(2, 10000)
    r = 6*k*(10**10+10**9)+5*L*2*err+6*k*(2*10**24+2*err)
    assert r/F(99, 100) < F(2, 10**7)
    assert 2*T*F(2, 10**7)/F(99, 100) < F(1, 10**6)
    print("Full error in stiffness norm < 0.0002")
    print("Integrated scalar gradient error per sqrt(sigma) < 0.000001")

    def sinc(x, n):
        return sum((-1)**i*x**(2*i)/factorial(2*i+1) for i in range(n+1))
    A, B = F(96, 100), F(104, 100)
    scale = 3*(B-A)/(2*(B**3-A**3))
    # Sinc decreases over the two short positive arguments.
    low = scale*l*sinc(2*hi/120, 3)**6*sinc(2*hi/25, 3)
    high = scale*h*sinc(2*lo/120, 4)**6*sinc(2*lo/25, 4)
    assert F(87405, 100000) < low < high < F(87407, 100000)
    assert 4*lo*A > 9
    lapse = 2*F(145, 100)*k/10/(A*3)
    assert lapse*2*10**9 < F(1, 10**22)
    assert F(198, 1000)**2 > F(389, 10000)
    assert (F(198, 1000)+lapse)**2 < F(99, 100)*F(1, 5)**2
    ml, mh = F(874, 1000), F(8742, 10000)
    assert ml < low-F(2, 10**6) < high+F(2, 10**6) < mh
    sigma = F(1, 80000)
    x = F(14, 10)*ml*sigma
    assert mh*sigma < F(1093, 10**8)
    assert (1-F(49, 1000)*sigma)*(x-x**3/6) > F(1529, 10**8)
    assert F(14, 10)*mh*sigma < F(1531, 10**8)
    print("0.8740 < M < 0.8742. Zero exterior reading at zero scalar fraction.")
    print("Ideal port at sigma=1/80000: 1.529e-5 < mean score < 1.531e-5")
    for q in (F(1), F(1, 2), F(1, 10), F(1, 1000)):
        s = sigma/(sigma+(1-sigma)*q)
        assert s*q/(1-s+s*q) == sigma
        print(f"At p=1/80000, assumed charge ratio {float(q):.3f} implies sigma {float(s):.9f}")


def direct():
    # Direct space integration of the charge, including the motion of mass.
    # Axial marginal w. W = -w'/(2 pi r), Laplacian W = -w'''/(2 pi r).
    def deriv(r, n):
        z = 3-60*r
        return 60*(-60)**n*sum((-1)**j*comb(6, j)*max(0., z-j)**(5-n)
                                for j in range(4))/factorial(5-n)
    def average(fun, a, b, count):
        h = (b-a)/count
        return h*fsum(fun(a+h*(j+.5)) for j in range(count))
    def transform(n, count):
        return average(lambda r: -2*deriv(r, n)*sin(2*pi*r)/(2*pi), 0, .05, count)
    for n in (12000, 24000):
        axial = transform(1, n)
        moved = transform(3, n)/(2*pi)**2
        assert abs(moved+axial) < 1e-8
        radial = 3*average(lambda r: r*sin(2*pi*(1.25-r)), .96, 1.04, n)/(1.04**3-.96**3)
        mean = sqrt(pi)/4*(3*axial+moved)*radial
        assert abs(mean-.874059289) < 1e-8
        print(f"{n} midpoint cells, signed pressure {3*axial:.8f}  moved {moved:.8f}  M0 {mean:.8f}")


if __name__ == "__main__":
    certify()
    direct()
    print("Model calculations only.")
