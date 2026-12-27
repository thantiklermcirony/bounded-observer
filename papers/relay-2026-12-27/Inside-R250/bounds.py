"""Outward intervals for the full clipped example. Standard-library integer arithmetic."""
from fractions import Fraction as F
from functools import lru_cache
from bisect import bisect_left,bisect_right
from math import factorial
W,n=269,256
N=n*W
scale=10**22

def floor(x):return (scale*x)//1
def ceil(x):return -floor(-x)

def atan(q):
    # alternating positive start, stop at negative term
    x=sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(24))
    return x,x+F(1,49*q**49)
p0,p1=atan(5)
q0,q1=atan(239)
pi0,pi1=F(floor(16*p0-4*q1),scale),F(ceil(16*p1-4*q0),scale)
assert 3<pi0<pi1<F(22,7)

def cos_poly(x,m):
    return sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(m+1))

def logcore(y):
    # 1 <= y <= 2. Sum log(y) via twice atanh. Exact geometric tail.
    t=(y-1)/(y+1)
    assert 0<=t<=F(1,3)
    a=2*sum(t**(2*j+1)/(2*j+1) for j in range(24))
    return a,a+2*t**49/(49*(1-t*t))
L0,L1=logcore(F(2))
def loss(y):
    assert 0<y<1
    k=0
    while y<1:y*=2;k+=1
    a,b=logcore(y)
    return k*L0-b,k*L1-a

@lru_cache(None)
def spectrum():
    lo=[0];hi=[0];p=[];q=[]
    for j in range(1,W+1):
        u=F(j,2*W+1)
        x=cos_poly(u*pi1,15)
        y=cos_poly(u*pi0,16)
        assert 0<x<y<1
        a=F(floor(x*x),scale)
        b=F(ceil(y*y),scale)
        lo.append(floor(loss(b)[0]))
        hi.append(ceil(loss(a)[1]))
        p.append(scale-ceil(b))
        q.append(scale-floor(a))
        assert 0<lo[j]<=hi[j]<lo[j]+10**6 and hi[j-1]<lo[j]
    return lo,hi,p,q

def sums(xs):
    a=[0]
    for v in xs[1:]:a.append(a[-1]+v)
    return a

@lru_cache(None)
def partition():
    lo,hi,_,_=spectrum()
    L,H=sums(lo),sums(hi)
    r=W
    cases={}
    counts=[0]*4
    # For each D choose the weak group by exact interval comparisons.
    for D in range(W,N):
        while True:
            d=D-n*(W-r)
            assert d>=r>=1
            if d*hi[r]<n*L[r]:break
            assert d*lo[r]>n*H[r]
            r-=1
        if r<W:assert d*lo[r+1]>n*H[r]
        cases[D]=(r,d)
        if D<300:
            assert r==W and D*hi[28]<L[W] and D*lo[W-57]>H[W]
            counts[0]+=1
        elif D<3250:
            assert r==W and D*hi[W]<110*L[W]
            for i in (1,2):
                assert D*sum(lo[i::2])>(len(lo[i::2])+2)*H[W]
                assert D*lo[i+2*(len(lo[i::2])-1)]>2*H[W]
            counts[1]+=1
        elif r>1:
            # Centers have 6 <= a_i <= n-6. All other vertices can be leaves.
            first=bisect_left(lo,(6*H[r]+d-1)//d,1,r+1)
            last=bisect_right(hi,((n-6)*L[r])//d,1,r+1)
            assert 2*(last-first)>=r
            counts[2]+=1
        else:counts[3]+=1
    return cases,counts

def minus_exp(x):
    # Enclose exp(-x) by two Taylor sums at x/512 and nine squarings.
    x/=512
    assert 0<x<1
    a=sum((-x)**j/factorial(j) for j in range(22))
    b=a+x**22/factorial(22)
    for _ in range(9):
        a,b=F(floor(a*a),scale),F(ceil(b*b),scale)
    assert 0<=a<=b<=1
    return a,b

@lru_cache(None)
def rate(D):
    assert W<=D<=N
    if D==N:return F(0),F(0)
    r,d=partition()[0][D]
    lo,hi,p,q=spectrum()
    t0=F(n*sum(lo[:r+1]),scale*d)
    t1=F(n*sum(hi[:r+1]),scale*d)
    e0=minus_exp(t1)[0]
    e1=minus_exp(t0)[1]
    a=(F(n*sum(p[:r]),scale)-d*(1-e0))/N
    b=(F(n*sum(q[:r]),scale)-d*(1-e1))/N
    assert 0<a<=b<=1 and b-a<F(1,10**14)
    return a,b

def dimension(m):
    # Use the exact 5% binomial tail. Range-reduce powering through interval rounding.
    def tail(D):
        l,h=rate(D)
        p,q=F(1),F(1)
        a,b=1-h,1-l
        k=m
        while k:
            if k%2:p,q=F(floor(p*a),scale),F(ceil(q*b),scale)
            k//=2
            a,b=F(floor(a*a),scale),F(ceil(b*b),scale)
        assert q<F(1,20) or p>F(1,20)
        return q<F(1,20)
    l,r=W-1,N
    while r-l>1:
        j=(l+r)//2
        if tail(j):l=j
        else:r=j
    assert (l==W-1 or tail(l)) and not tail(r)
    return r

if __name__=="__main__":
    cases,counts=partition()
    print(len(cases),'nontrivial capacities certified. Cases by projection construction:',counts)
    print('D      weak   slots  minimum return bracket (outward decimals)')
    for D in (W,2*W,4096,N//4,N//2,3*N//4,9*N//10,N-1,N):
        r,d=cases.get(D,(0,0))
        a,b=rate(D)
        print(f'{D:5}  {r:5}  {d:5}  [{a*10**16//1:016d}, {-((-b)*10**16//1):016d}] x 10^-16')
    print('Fixed trials with zero returns. 95 percent lower dimension, fraction, layout lower bound')
    for m in [1,4,5,10,25,50,100,500,1000,10000,10**5,10**6,10**8,10**12,10**15,10**16]:
        d=dimension(m)
        volume=135**2+26+W*n+(2308-160-n+1)*d+(2308-160-n)*W
        print(f'{m:17}   {d:5}   {d/N:.6f}   {volume:10}')
