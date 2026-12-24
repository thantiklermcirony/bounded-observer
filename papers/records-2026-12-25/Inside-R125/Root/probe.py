"""Rational enclosures for a second internal phase probe after copying."""
from fractions import Fraction as F
from math import comb, factorial
from functools import lru_cache

def table(row):
    P=[row.get(i,F(0)) for i in range(17)]
    assert sum(P)==1
    return P

A=table({0:F(1,9360),9:F(521,2880),12:F(7,12),13:F(21,832),14:F(9,80),15:F(47,480)})
C=table({9:F(85,448),12:F(15,32),13:F(15,64),15:F(3,32),16:F(3,224)})
diff=[x-y for x,y in zip(A,C)]
rows=[diff,[(x+y)/2 for x,y in zip(diff,diff[::-1])]]
M=[F(j-8,8) for j in range(17)]
for k,row in zip((5,6),rows):
    R=row.copy()
    for _ in range(k):
        assert sum(R)==0
        for h in range(1,len(R)):R[h]+=R[h-1]
        R.pop()
    assert max(R)<0 if k==6 else min(R)>0
    m=sum(v*x**k for v,x in zip(row,M))
    print("first difference of moments",k,m,"absolute coefficient mass",abs(sum(R)))
    assert m==-F(factorial(k),8**k)*abs(sum(R))

# J_k = integral f^k da on 4..64. f=(1-4/a)^3.
# log(16) = 8 atanh(1/3). Bound the tail by a geometric sum.
log16=8*sum(F(1,(2*i+1)*3**(2*i+1)) for i in range(60))
logerr=9*F(1,3**121)
def integral(k):
    m=3*k
    return 60-4*m*log16+4*sum((-1)**j*comb(m,j)*F(1,j-1)*(1-F(1,16**(j-1))) for j in range(2,m+1))
N=64
J=[integral(i+1) for i in range(N+1)]
assert all(0<x<=60 for x in J) and all(x>y for x,y in zip(J,J[1:]))
# g(x)=x^(-1/2); g''(x)<6 for x>=1/2. lambda=1/(64 sqrt(2) P0).
L=F(1000,64*2**40)
eps=F(9,20)
assert eps+L<F(451,1000)
# |df/dlog(a)|<=4/9, |d^2f/dlog(a)^2|<=3/2
assert (eps+L)*(4+5*F(4,9)+F(3,2))<4
assert (eps+L)*(8+2*F(4,9)+F(3,2))<8
assert (eps+L)*(1+F(4,9))<1
phase_err=F(60,32)*(L*L+eps**(N+1)/(1-eps))+4*3*(N+1)*logerr/(1-eps)/32
grid=10**22
def rnd(x):return F(round(x*grid),grid)
@lru_cache(None)
def angle(x):
    q=F(0)
    for i in range(N+1):
        q+=F(comb(2*i,i),4**i)*(-x)**i*J[i]/32
    assert 0<q<3
    return rnd(q)
@lru_cache(None)
def quadrature(x,j):
    return rnd(sum((-1)**k*x**(2*k+j)/factorial(2*k+j) for k in range(25)))
err=phase_err+F(2,grid)+F(3**49,factorial(49))
assert (err+F(5,grid))*3**10<F(1,10**16)
@lru_cache(None)
def phase(x,g,j):
    if g==1:return quadrature(angle(x),j)
    y=angle(x)*g/1024
    c=quadrature(y,0)
    s=quadrature(y,1)
    for _ in range(10):c,s=rnd(c*c-s*s),rnd(2*c*s)
    return (c,s)[j]
def probs(P,v,j,g):
    return sum(weight*(1+phase(x*v,g,j))/2 for weight,x in zip(P,M) if weight)
print("Per-probability absolute error before display < 1e-16")
for v,gain in [(F(1,10),1),(F(1,4),1),(eps,1),(F(1,10),656)]:
    print('Gain',gain)
    for i,row in enumerate(rows):
        a=A if not i else [(x+y)/2 for x,y in zip(A,A[::-1])]
        c=C if not i else [(x+y)/2 for x,y in zip(C,C[::-1])]
        for j in [0,1]:
            first=probs(a,v,j,gain);last=probs(c,v,j,gain)
            gap=first-last
            assert abs(gap)>F(2,10**16)
            if gain==656 and j==0:assert gap<-F(21,100)
            print("%4.2f %s %s   A %.14f  C %.14f  A-C %+.10e"%(float(v),["plus","fair"][i],"XY"[j],float(first),float(last),float(gap)))
