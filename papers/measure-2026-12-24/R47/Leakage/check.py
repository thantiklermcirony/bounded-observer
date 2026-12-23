"""Sharp exposure bounds for the positive square-sum clock. Integer certificates."""
from math import isqrt,sqrt,pi
from fractions import Fraction as F
from itertools import product
import numpy as np

def pair(x):
    for j in range(isqrt(x)+1):
        i=isqrt(x-j*j)
        if i*i+j*j==x:return (i,j)
    return None
def triple(x):
    for k in range(isqrt(x)+1):
        t=pair(x-k*k)
        if t is not None:return (*t,k)
    raise ValueError(x)
def tv(a,b):
    return sum(abs(x-y) for x,y in zip(a,b,strict=True))/2
def trade(R):
    # Body index t=-1,...,R-1. Source zero takes clock t+1, source one takes clock t.
    b0=[F(1,R-1)]*(R-1)
    l0=[F(0)]+b0+[F(0)]
    l1=l0.copy()
    r0=[F(0)]+[F(1,R)]*R
    r1=r0[::-1]
    for h in range(41):
        u=F(h,40)
        p=[a*(1-u)+b*u for a,b in zip(l0,r0)]
        q=[a*(1-u)+b*u for a,b in zip(l1,r1)]
        db,dc=tv(p,q),tv(p[1:],q[:-1])
        assert R*db+(R-1)*dc==1
        assert db==u/R and dc==(1-u)/(R-1)
    # Verify dual potentials on and just outside a longest chain.
    f=[1-j for j in range(-1,R)]
    g=list(range(R))
    assert all(f[j]+g[j]==2 and f[j+1]+g[j]==1 for j in range(R))
    assert max(f)-min(f)==R

def chains():
    # No four distinct integer squares in arithmetic progression is external.
    assert all((x*x+y*y)%7 or x==y==0 for x,y in product(range(7),repeat=2))
    assert 24%7!=0
    for start in range(49):
        assert any((start+24*i)%7==0 and (start+24*i)%49!=0 for i in range(14))
    for r,start,t in [(3,1,1),(13,66986,2),(65,1,3)]:
        chain=[]
        for j in range(r):
            x=start+24*j
            v=(isqrt(x),) if t==1 else pair(x) if t==2 else triple(x)
            assert v is not None and sum(z*z for z in v)==x
            chain.append(v)
        # Constant shell chosen so all companion body weights are 1 mod 4.
        for i in range(-1,r):
            b=1+24*(r-i-1)
            assert sum(z*z for z in triple(b))==b
            if i>=0:assert b+24+start+24*i==start+24*r+1
            if i<r-1:assert b+start+24*(i+1)==start+24*r+1
        trade(r)
        print('clock components',t,'length',r,'clock-only success (common body)',F(1,2)+F(1,2*(r-1)))
        if t<=2:print('witness',chain)
    assert all(not (p*p-q*q==105 and q*q-z*z==105)
               for p,q,z in product(range(54),repeat=3))
    print('Odd-step exclusion also follows directly modulo 4.')

def phase(M):
    # Ordered Lucas-Walecki-Williams type list. Use one distinguished
    # rotor frequency 1..M and three to make the required clock load.
    f=[j//2 if j%2==0 else M-1-j//2 for j in range(M)]
    assert sorted(f)==list(range(M))
    assert sorted((b-a)%M for a,b in zip(f,f[1:]))==list(range(1,M))
    start=M*M+2
    c=[]
    for j in range(M):
        x=start+24*j
        p=f[j]+1
        row=(p,*triple(x-p*p))
        assert sum(y*y for y in row)==x
        c.append(row)
    for j in range(M-1):
        b=1+24*(M-2-j)
        assert sum(k*k for k in triple(b))==b
        for x in [0,1]:
            assert b+24*x+sum(v*v for v in c[j+1-x])==start+24*(M-1)+1
    # A common rank-one PVM of the full clock. It mixes its occupied modes.
    V=np.exp(2j*pi*np.outer(np.arange(M),np.array(f)+1)/M)/sqrt(M)
    assert np.max(abs(V.conj().T@V-np.eye(M)))<1.e-12
    body0=V[:,1:]*sqrt(M/(M-1))
    body1=V[:,:-1]*sqrt(M/(M-1))
    overlaps=np.sum(body0*body1.conj(),axis=1)
    assert abs(overlaps[0]-1)<1e-12
    assert np.max(abs(overlaps[1:]+1/(M-1)))<1e-12
    success=(1+sum(np.sqrt(np.maximum(0.,1-abs(overlaps[1:])**2)))/M)/2
    assert abs(success-(1+sqrt(1-2/M))/2)<1e-12
    return success

if __name__=='__main__':
    if not __debug__:raise SystemExit('enable assertions')
    chains()
    for m in range(4,130,2):
        joint=phase(m)
        if m in (4,8,16,32,64,128):
            print('M=%d E=%d clock alone %.10f joint %.10f'%(m,m*m+3+24*(m-1),
                  .5+.5/(m-1),joint))
    print('All tested preparations and all clock readings passed.')
