"""The exact one-angle cost for the finite half-share proxy."""
import sys
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
if not __debug__:raise RuntimeError('Enable assertions')
base=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base/'Draft-R560' if (base/'Draft-R560').exists() else base/'R560-gap'))
import axis

def value(L,z):
    # Anti-periodic shift: the wrap coefficient changes from zero to +1.
    a=[[0]*(4*L) for i in range(4*L)]
    for j in range(L):
        for h in (0,1):
            i=4*j+2*h
            k=4*j+2*(1-h)
            a[i][i]=a[i+1][i+1]=11*z
            a[i][i+1]=-2*z*(4+z)
            a[i+1][i]=-2*(4*z+1)
            a[i][k+1]=2*z*(z-1)
            a[i+1][k]=2*(z-1)
            t=i+4*(2*h-1)
            a[i][t%(4*L)]=a[i+1][t%(4*L)+1]=(-2 if 0<=t<4*L else 2)*z
    return Q(axis.determinant(a),z**(4*L))

def square_root(p):
    c=[isqrt(p[0])]
    for i in range(1,len(p)//2+1):
        d=p[i]-sum(c[j]*c[i-j] for j in range(1,i))
        assert d%(2*c[0])==0
        c.append(d//(2*c[0]))
    assert [sum(v*w for j,v in enumerate(c) for k,w in enumerate(c) if j+k==i)
            for i in range(len(p))]==p
    return c

def polynomial(L):
    def times(p,c):return [s-c*t for s,t in zip([0]+p,p+[0])]
    pts=[(Q((j-1)**2,j),value(L,j)) for j in range(1,L+2)]
    coeff=[0]*(L+1)
    for x,y in pts:
        b=[y]
        for u,_ in pts:
            if u!=x:b=[v/(x-u) for v in times(b,u)]
        coeff=[s+t for s,t in zip(coeff,b)]
    assert all(x.denominator==1 for x in coeff)
    assert axis.at(coeff,Q((L+1)**2,L+2))==value(L,L+2)
    return list(map(int,coeff))

def half_bounds(o,a,n):
    return tuple((x+y)//2 for x,y in zip(axis.bounds(o,n),axis.bounds(a,n)))
def test(L):
    o=axis.isolate(axis.poly(L))
    a=axis.isolate(square_root(polynomial(L)))*2
    assert len(a)==len(o)==L
    n=1
    while half_bounds(o,a,n)[0]>0:n+=1
    assert half_bounds(o,a,n)[1]<0
    print(L,axis.crossing(o),n,axis.crossing(a))
    if L==8:
        print('Half-share: n times coefficient at n =',n-1,half_bounds(o,a,n-1))
        print('Half-share: n times coefficient at n =',n,half_bounds(o,a,n))
if __name__=='__main__':
    print('L, first negative slice harmonic at shares 1, 1/2, 0. Intervals in units of 10^-20.')
    for L in (2,4,6,8,10,12,14,16):test(L)
