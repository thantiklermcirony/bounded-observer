"""Test reconstruction of a generator by shifted clock potentials, s=1."""
from math import comb, factorial, exp, log, sqrt
from fractions import Fraction as F
from collections import defaultdict


def coefficients(n):
    # Keys are free clock times in units of 1/M. Coefficients give Q'_t.
    table = defaultdict(lambda: [F(0)]*n)
    for r in range(n):
        for j in range(r+1):
            table[F(2*j-r, 2)][r] += F((-1)**j*comb(n,r+1)*comb(r,j), factorial(r))
    return sorted(table.items())


def exact(n):
    tab = coefficients(n)
    for ix in range(1,11):
        for iy in range(-2,3):
            x,y = F(ix,10),F(iy,3)
            rhs = sum(sum(c*(y+t*x)**(r+1)/(r+1) for r,c in enumerate(col)) for t,col in tab)
            assert rhs*x == y*(1-(1-x)**n)
            assert x*sum(sum(c*(y+t*x)**r for r,c in enumerate(col)) for t,col in tab) == 1-(1-x)**n


M,lower = .8, 1/3
# k(2)=2 in each example, d=k-1. The controller only requests free drifts.
laws = {
    'quadratic':(lambda d:sqrt(2*(d+1)), lambda w:w),
    'cubic':(lambda d:(6*(d+1/3))**(1/3),lambda w:w*w/2),
    'exponential':(lambda d:2+log((d+1)/2),lambda w:2*exp(w-2))
}


def test(law,h,n):
    inverse, speed = laws[law]
    assert lower <= 1/speed(2.4) < 1/speed(1.6) <= M
    def drift(d):
        assert 3/32 < d < 3
        return 1/(M*speed(inverse(d)))

    def rhs(w):
        return 1-(1-1/(M*speed(w)))**n

    approx = 2.
    dt=h/4096
    for _ in range(4096):
        a=rhs(approx)
        b=rhs(approx+a*dt/2)
        c=rhs(approx+b*dt/2)
        e=rhs(approx+c*dt)
        approx+=dt*(a+2*b+2*c+e)/6
    bound=abs(h)*(1-lower/M)**n
    assert abs(approx-2-h) <= bound+1e-11
    steps = [(float(t),list(map(float,col))) for t,col in coefficients(n)]
    def integrate(repeats):
        d,y=1.,.2
        for _ in range(repeats):
            for t,col in steps+steps[::-1]:
                y+=t*drift(d)
                z=0.
                for a in reversed(col):
                    z=z*y+a
                d+=h*z/(2*M*repeats)
                y-=t*drift(d)
        return inverse(d)
    errors = [abs(integrate(r)-approx) for r in (128,512,2048)]
    assert errors[2]<.0001 and errors[2]<errors[0]
    print(f'{law:12s} {h:+.1f} {n:d}   {abs(approx-2-h):.7f}   {bound:.7f}  '+' '.join(f'{v:.7f}' for v in errors))


if __name__ == '__main__':
    for n in range(1,10):
        exact(n)
    print('450 rational value and derivative pairs passed, orders 1 through 9.')
    print('Law           step N   bias        bound      product errors, 128 / 512 / 2048 rounds')
    for n in (3,8):
        for law in laws:
            for h in (.4,-.4):
                test(law,h,n)
