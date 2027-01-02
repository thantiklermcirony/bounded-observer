"""R601 exact rational checks for the long-wave hierarchy. Python standard library."""
from fractions import Fraction as F
from math import factorial,comb,isqrt

def principal(x,n,inflate=False):
    # Positive pivots test for xI - T_0 on n sites, with an optional tail bound.
    # All x used here are strictly above the norm bound on the complementary tail.
    p=x-F(17,18)
    for j in range(2,n+1):
        if p<=0:return False
        p=x-F(1,j*j)-F(1,6*j*(j-1))**2/p
    if inflate:
        bound=F(4,3*(n+1)**2)
        assert x>bound
        p-=F(1,6*n*(n+1))**2/(x-bound)
    return p>0

def radius():
    n=10
    lo=F(17,18)
    hi=F(71,72)
    for _ in range(85):
        mid=(lo+hi)/2
        if principal(mid,n):
            hi=mid
        else:
            lo=mid
    scale=10**16
    l=int(scale*lo)
    u=l+1
    assert not principal(F(l,scale),n)
    assert principal(F(u,scale),n,True)
    print('largest eigenvalue between',l,'and',u,'in units 1e-16')
    scale2=10**14
    rlo=isqrt(16*scale2**2*scale//u)
    rhi=isqrt(16*scale2**2*scale//l)+1
    assert rlo*rlo*u<16*scale2**2*scale<rhi*rhi*l
    print('launch Taylor radius in r between',rlo,'and',rhi,'in units 1e-14')

def exact(total=25):
    # Work on 1..total. A power of order p can reach at most site p.
    zero=[F(0)]*(total+1)
    e=zero.copy()
    e[1]=F(1)
    def B(v,j):
        return v[j]-(v[j-1]+(v[j+1] if j<total else 0))/6-(v[1]/18 if j==1 else 0)
    w=[zero]
    prev,now=zero,e
    for p in range(1,total+1):
        nxt=[F(0)]+[-(B(w[-1],j)+(e[j]/4 if p==1 else 0))/(16*j*j) for j in range(1,total+1)]
        w.append(nxt)
        assert nxt[p]==-F(1,64*96**(p-1)*factorial(p)**2)
        assert not any(nxt[p+1:])
        # Coefficient after substituting nu=64 z/(1-z)^2.
        coeff=[sum(w[k][j]*(64**k)*comb(p+k-1,p-k) for k in range(1,p+1)) for j in range(total+1)]
        assert all(-now[j]==j*coeff[j] for j in range(total+1))
        assert sum(x*x for x in now)<=p*p
        vec=[F(0)]+[now[j]/j for j in range(1,total+1)]
        prev,now=now,[F(0)]+[2*(now[j]-2*B(vec,j)/j)-prev[j] for j in range(1,total+1)]
    print('direct and Chebyshev coefficients, support, leading term and norm passed through order',total)
    x=F(1,5)
    for p in (4,8,12,16,20):
        tail=x**(p+1)*(p+1-p*x)/(1-x)**2
        print('weighted launch tail after',p,'at |zeta| <= 1/5 bounded by',tail)

def reach(limit=30):
    # Cost labels starting on the launch boundary, including all allowed shifts.
    sites={(0,m) for m in (-2,0,2)}
    for a in range(1,limit+1):
        sites.update({(a,m+h) for b in (1,2) for k,m in sites if k==a-b for h in range(-b,b+1,2)})
        assert {m for k,m in sites if k==a}==set(range(-a-2,a+3,2))
    # First possible lost power from any excluded harmonic l.
    for K in range(2,16):
        for m in range(-K,K+1):
            c=min(a+abs(m-l) for a,l in sites if abs(l)>K)
            assert c==2*K-abs(m)
    print('power support through degree',limit,'and cutoff cost for radii 2 to 15 passed')

if __name__=='__main__':
    radius()
    exact()
    reach()
