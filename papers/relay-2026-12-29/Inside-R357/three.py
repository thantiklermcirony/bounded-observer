"""The three waiting lengths. Exact rational arithmetic for test cases."""
from fractions import Fraction as F
from math import isqrt
from ticks import observe, param, fit


def triple(s):
    l,a,b=(1-v for v in s)
    R=a/l
    S=b/l
    D=(3*R-2)**2-8*(S-1)
    # For the rational test cases the discriminant is a rational square.
    root=F(isqrt(D.numerator),isqrt(D.denominator))
    assert root*root==D
    x=(3*R-2-root)/4
    y=(3*R-2+root)/4
    assert x<1 and x<=R-1 and y>R-1
    mu=x*x+(R-1-x)*(1-x)
    return x,mu,l/(1-x)


if __name__=='__main__':
    t=observe(F(1,4),F(-4,5),F(1,2))[1:4]
    c=F(-319,425)
    h=F(867,1984)
    u=[1-h*(1-x) for x in [c,2*c*c-1,4*c**3-3*c]]
    assert t[:2]==u[:2] and u[2]!=t[2] and 0<h<=F(1,2)
    print('Fluctuating clock:',*t)
    print('Regular clock:',*u)
    N=0
    for j in range(13):
        q=F(j,36)
        for k in range(-9,9):
            c=F(k,9)
            for p in (F(1,2),F(3,5),F(1,7)):
                s=observe(q,c,p)[1:4]
                x,mu,h=triple(s)
                assert (x,mu)==param(q,c) and h==2*p*(1-p)
                low,high=fit(x,mu)
                assert low<=q<=high and high-low<=F(1,2**48)
                N+=1
    print(N,'exact triples, weights and clock brackets passed.')
