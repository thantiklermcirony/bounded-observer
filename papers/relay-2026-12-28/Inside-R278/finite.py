"""Exact-arithmetic, conservative upper bound with independent Bernoulli trials.
The two input rates and the two final frequencies may be provided on the command line.
For one-sided lower limits, allocate alpha=1/20 equally across four groups.
Use ln(80)<4.4. No assumptions on rates beyond p and omission lower bounds.
"""
from fractions import Fraction as F
from math import isqrt
import sys
def up(x):
    n=x.numerator*10**24
    y=isqrt(n//x.denominator)
    return F(y+(y*y*x.denominator<n),10**12)
def cap(p,untouched):
    if p<F(1,2):return F(1,2)
    r=up(1-p)
    L=F(4,3)*up(p*(1-p))+up(1-untouched)
    v=min(F(2,3),5*L/(4*r)) if r else F(0)
    cross=(L+r*v)**2/3+r*r*(F(4,15)-3*v*v/5)
    return min(F(1,2),(1+3*cross)/4)
def evaluate(entries):
    assert len(entries)==4
    assert all(0<=m<=n and n>0 for m,n in entries)
    p,u,a,b=[max(F(0),F(m,n)-up(F(11,5*n))) for m,n in entries]
    limit=cap(p,u)
    return limit,min(a,b)>limit
if __name__=='__main__':
    if len(sys.argv)>1:
        data=[tuple(map(int,x.split('/'))) for x in sys.argv[1:]]
        v,flag=evaluate(data)
        print('Exact upper',v,'approximately',float(v),'both lower rates exceed the bound',flag)
    else:
        import sphere,noisy
        for p in [F(7,10),F(8,10),F(19,20),F(99,100)]:
            for u in [F(1),F(99,100),F(95,100)]:
                v=cap(p,u)
                opt=sphere.value(float(p)) if u==1 else noisy.optimize(float(p),float(u))
                assert opt<=float(v)+1.e-7
        print('Twelve conservative checks against optimization passed.')
        for b in (30000,40000):
            v,flag=evaluate([(x,100000) for x in [95000,100000,90000,b]])
            print(f'Synthetic counts. Crossed {b}, joint threshold {float(v):.8f}, flag {flag}')
            assert flag==(b==40000)
