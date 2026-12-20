"""Bounds and independent quadrature for TwoShell.md. No experiment. Stdlib."""
from fractions import Fraction as F
from math import comb, factorial, pi, sin, cos, sqrt, fsum


def prove():
    lo, hi = F(314159, 100000), F(314160, 100000)
    def atan_bounds(n):
        terms = [F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(10)]
        return sum(terms), sum(terms[:-1])
    a, b = atan_bounds(5)
    c, d = atan_bounds(239)
    assert lo < 16*a-4*d < 16*b-4*c < hi
    l, u = F(177245, 100000), F(177246, 100000)
    assert l*l < lo < hi < u*u
    w = 2*hi
    P, X, D, Y = 1400000, 1800000, 750000000, 10**9
    assert u*w*w*F(43, 10)*20**3/2 < P
    assert u*11*20**4/2 < X and u*3*78*20**5/2 < D
    k = (P+F(D, 2))/Y
    assert k < F(2, 5)
    assert 38 < (2*lo)**2-k*D/Y < w**2+k*D/Y < 41
    T, L = F(5, 4), F(1, 10**15)
    assert w*(P+F(D, 3)) < 10**10 and w*X < 10**8
    assert w*X+2*P*(1+T*w) < 10**8
    H = 4*10**8
    assert 3*(L*2+2*L**2/3) <= 8*L and 3*10**8+10**8 <= H
    residual = 2*10**10 + H*(F(2, 6)+1+8*L/6)+8*L*10**8+2*10**8
    assert residual < 10**11
    err = T*(2+T)*10**11*L
    assert err < F(1, 1000)
    U = D/L+L*H
    energy = (X**2+4*L**2*P**2+F(D**2, 3)/L**2+U**2/6
              +2*k*Y*U/L+41*Y**2/L**2)/2
    assert energy < 10**50 and D/L/10**35 < F(1, 10**11)
    print(f"abs kappa < {float(k):.7g}   initial energy < 1e50   response error <= {float(err):.8g}")
    a, b, c, d = (F(x, 100) for x in (96, 104, 164, 172))
    assert b+F(1, 20) < T < c-F(1, 20)
    low = l/(2*b)*(1-(w/20)**2/6)*(1-(w/25)**2/2)
    high = u/(2*a)
    assert F(81, 100) < low < high < F(93, 100)
    assert F(80, 100) < low-err < high+err < F(94, 100)
    n = 3/(4*lo)*(1/(b**3-a**3)+1/(d**3-c**3))
    N = (1/a+1/c-2/d)/(4*lo)
    v = F(18, 100)
    assert N < F(389, 10000) and n < F(1347, 1000)
    assert T**4*F(1347, 1000)*F(389, 10000)*100/99 < (2*v)**2
    amp, x = F(7, 10), F(112, 100)
    assert 2*amp*F(4, 5) == x and 2*amp*F(94, 100) < lo/2
    sine = x-x**3/6+x**5/120-x**7/5040
    t = 2*amp**2*v
    vis = 1-t+t*t/2-t**3/6
    assert sine > F(9, 10) and vis > F(5, 6) and sine*vis > F(75, 100)
    print(f"mean enclosure [{float(low-err):.6f}, {float(high+err):.6f}] (endpoints rounded)")
    print(f"variance < 0.18   mean score > {float(sine*vis):.6f} (rounded down to 0.75 for test)")
    margin = F(3, 8)-F(3, 100)
    assert all((2*i-256 >= 96) == (i >= 176) for i in range(257))
    a = 256*margin**2/2
    assert sum(a**i/factorial(i) for i in range(45)) > 4*10**6
    print("Independent trials, 176/256 gate. Each Hoeffding tail < 2.5e-7")
    for p, idx in ((F(103, 200), range(176, 257)), (F(86, 100), range(176))):
        tail = sum(comb(256, i)*p**i*(1-p)**(256-i) for i in idx)
        assert tail < F(1, 4000000)
        print(f"iid adverse boundary match probability {float(p):g}  exact binomial tail ~ {float(tail):.7g}")


def quadrature():
    # Volume average by composite Simpson, cross-checked by a primitive.
    w = 2*pi
    a, b, n = .96, 1.04, 1024
    dr = (b-a)/n
    def integrand(r):
        return r*sin(w*(1.25-r))
    def primitive(r):
        return r*sin(w*(r-1))/w+cos(w*(r-1))/w**2
    scale = 3*sqrt(pi)/2/(b**3-a**3)*(sin(w/120)/(w/120))**6
    simpson = dr/3*fsum(integrand(a+j*dr)*(1 if j in (0, n) else 2+2*(j%2))
                       for j in range(n+1))
    value = scale*simpson
    assert .81 < value < .93 and abs(value-scale*(primitive(b)-primitive(a))) < 1e-12
    print(f"Uncorrected inner-shell average: {value:.9f}  outer: 0")


if __name__ == "__main__":
    prove()
    quadrature()
    print("Quadratic source, linear detector. No trial data.")
