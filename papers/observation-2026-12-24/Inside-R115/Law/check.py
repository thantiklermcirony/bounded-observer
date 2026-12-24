"""Exact interpolation and a new-launch check."""
from fractions import Fraction as F
from math import comb
if not __debug__:raise RuntimeError('Enable assertions')
def mul(p,r):
    out=[F(0)]*(len(p)+1)
    for i,v in enumerate(p):
        out[i]-=v*r
        out[i+1]+=v
    return out
def row(z,j,n):return [comb(i,j)*z**(i-j) if i>=j else F(0) for i in range(n)]
def rank(a):
    n=len(a)
    for j in range(n):
        i=next((i for i in range(j,n) if a[i][j]),None)
        if i is None:return j
        a[j],a[i]=a[i],a[j]
        for i in range(j+1,n):
            t=a[i][j]/a[j][j]
            a[i]=[x-t*y for x,y in zip(a[i],a[j])]
    return n
def test(nodes,h):
    n=len(nodes)*h
    p=[F(1)]
    for z in nodes:
        for _ in range(h):p=mul(p,z)
    v=[row(z,j,n+1) for z in nodes for j in range(h)]
    assert all(sum(x*y for x,y in zip(q,p))==0 for q in v)
    assert rank([q[:-1] for q in v])==n
    for z in nodes:
        assert sum(x*y for x,y in zip(row(z,h,n+1),p))
    return p
for r in range(1,7):
    nodes=[F(j*j,7)-F(3,5) for j in range(r)]
    for h in range(2,6):test(nodes,h)
print('24 full-rank exact interpolation systems checked up to 30 coefficients')
print('All 24 next-degree polynomials vanish to precisely the required order')
p=test([F(-1),F(1)],2)
eta=sum(x*y for x,y in zip(row(F(0),0,5),p))/100
diff=-F(3,2)*F(3,20)**2/4*F(2,3)*eta
assert diff==-F(9,160000)
print('New Y=0, coupling change',eta,'log(b/c) fourth derivative change',diff)
print('PASS')