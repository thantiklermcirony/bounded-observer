"""Restricted phase clocks and a broadband stationary measurement. Standard library only."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, exp, factorial, lgamma, log, sqrt


def clock_error(x, m):
    # Binomial m+1 level clock, exact sector formula truncated in the Poisson tail.
    N = int(x + 16*sqrt(x) + 100)
    p = [exp(n*log(x)-x-lgamma(n+1)) for n in range(N+1)]
    q = [comb(m, j)*2.**(-m) for j in range(m+1)]
    err, mass = 0., 0.
    for n in range(N+m+1):
        s = z = 0.
        for j, a in enumerate(q):
            if 0 <= n-j <= N:
                r = a*p[n-j]
                s += r
                z += (-1)**j*r
        mass += s
        if s:
            t = z/s
            err += .5*s*t*t/(1+sqrt(max(0.,1-t*t)))
    assert abs(mass-1) < 1.e-10
    return err


# Rigorous lower bound on 1+Re(phi) for the compact doublet in Clock.md.
# Evaluate logs on a uniform rational grid using directed rational bounds.
grid = 200
digits = 10**18


def ln_on_unit_to_two(x):
    assert 1 <= x <= 2
    t = (x-1)/(x+1)
    p = t
    lo = F(0)
    for i in range(15):
        lo += (2*p)/(2*i+1)
        p *= t*t
    return lo, lo+2*p/(31*(1-t*t))


l2, u2 = ln_on_unit_to_two(F(2))


@lru_cache(None)
def bounds_f(n):
    if not n:
        return 0, 0
    x = y = F(n,grid)
    k = 0
    while y < 1:
        y *= 2
        k -= 1
    while y >= 2:
        y /= 2
        k += 1
    l,u = ln_on_unit_to_two(y)
    l += min(k*l2,k*u2)
    u += max(k*l2,k*u2)
    return (l*x*x*digits)//1, -((-u*x*x*digits)//1)


def corr(n):
    # 4*K = sum a_j f(t+j), j=-3,...,3
    lo = hi = 0
    for j,c in enumerate([1,-2,-1,4,-1,-2,1], -3):
        l,u = bounds_f(abs(n+grid*j))
        lo += min(c*l,c*u)
        hi += max(c*l,c*u)
    return F(lo,4*digits), F(hi,4*digits)


def certify():
    def atan_bound(q,n):
        return sum(F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(n))
    assert 16*atan_bound(5,9)-4*atan_bound(239,4) < F(31415927,10**7)
    j,_ = corr(0)
    assert j > F(217,100)
    kb = F(22,7)/j
    assert kb < F(29,20)
    assert F(22,7)*(2/j)*(1+kb) < F(267,100)**2
    g = min(corr(n)[0] for n in range(5*grid+1))
    assert g < 0
    gamma = min(1+g/j-kb/(2*grid),1-F(1,2)/j)
    assert gamma > F(13,20)
    # The sharper area coefficient uses pi and J rather than their crude bounds.
    assert (5+2*F(270802,100000))*(F(31415927,10**7)/j) < F(15072,1000)
    assert F(270802,100000)**2 > F(22,3)
    return float(gamma)


if __name__ == '__main__':
    print('Uniform decay rate certified above 0.65, computed lower estimate %.8f'%certify())
    print('clock levels  occupation    error         ratio to leading fixed-level term')
    for m in (0,1,2,3,4):
        for x in (20,100,500):
            err = clock_error(x,m)
            pred = .5 if not m else factorial(m)/(4*(4*x)**m)
            assert abs(err/pred-1)<.06 or x < 500
            assert err <= .5*factorial(m)/(2*x)**m+1.e-10
            print('%5d        %5d       %.6e    %.6f'%(m+1,x,err,err/pred))
    print('Broadband doublet. Mean occupation, vacuum lower, upper, sufficient area')
    for x in (10,16,20,32,48,64):
        floor = .5*exp(-x)
        upper = floor+1.335*x*exp(-.65*x)
        area = 15.073*x
        print('%5d    %.6e    %.6e    %.3f'%(x,floor,upper,area))
