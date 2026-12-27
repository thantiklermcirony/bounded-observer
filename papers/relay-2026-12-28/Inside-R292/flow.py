"""R292. Endpoint bounds using two separately measured displacement laws."""
import numpy as np
from math import sqrt
from fractions import Fraction as F
from collections import Counter

def labels(n):
    return np.arange(-((n-1)//2),n//2+1)

def displacement(U,n):
    d=len(U)//n
    J=np.arange(n)
    T=(abs(U.reshape(n,d,n,d))**2).sum(axis=(1,3))/d
    return np.array([T[(J+x)%n,J].mean() for x in labels(n)])

def bound(p,q,h):
    n=len(p)
    assert n>4*h and len(q)==n
    k=labels(n)
    f=k*(abs(k)<=h)
    g=k*(abs(k)<=2*h)
    x,y=[sqrt(v[abs(k)>h].sum()) for v in (p,q)]
    err=3*h*(x+y)+sqrt(g@g)*x*y
    mu=f@(p+q)
    return min(1.,(2*h+mu+err)/(2*h+1)),err,mu

def check(U,V,n,h):
    p,q,r=[displacement(X,n) for X in (U,V,V@U)]
    B,e,m=bound(p,q,h)
    k=labels(n)
    assert abs((k*(abs(k)<=2*h))@r-m)<=e+1.e-10
    assert r[k==1][0]<=B+1.e-10
    return B

def examples(h,weights):
    # Two realizations with the same segment return tables and hidden labels.
    # Match x with 1-x as often as possible, pair leftovers arbitrarily.
    p=Counter(dict(zip(range(-h,h+1),weights)))
    assert all(p[x]==p[-x] for x in p)
    q=p.copy()
    pairs=[]
    for x in list(p):
        a=min(p[x],q[1-x])
        pairs.extend([(x,1-x)]*a)
        p[x]-=a
        q[1-x]-=a
    pairs.extend(zip(p.elements(),q.elements()))
    n=sum(weights)
    assert len(pairs)==n
    expected=Counter(dict(zip(range(-h,h+1),weights)))
    for j in range(2):assert Counter(pair[j] for pair in pairs)==expected
    # Replacing y by -x preserves q and puts every label back.
    assert Counter(-x for x,y in pairs)==expected
    assert sum(x+y for x,y in pairs)==0
    rate=F(sum(x+y==1 for x,y in pairs),n)
    assert rate<=F(2*h,2*h+1)
    return rate

def layer(n,d,rng):
    # Alternating block gates with a random seam. No translation symmetry.
    k=n*d
    U=np.eye(k,dtype=complex)
    start=rng.integers(n)
    for j in range(0,n-1,2):
        idx=(np.arange(2*d)+d*(j+start))%k
        X=rng.normal(size=(2*d,2*d))+1j*rng.normal(size=(2*d,2*d))
        U[np.ix_(idx,idx)]=np.linalg.qr(X)[0]
    return U

if __name__=='__main__':
    rng=np.random.default_rng(292)
    total=0
    for n in (9,12,17,20):
        for d in (1,2,3):
            for h in range(1,min(5,(n-1)//4+1)):
                U,V=np.eye(n*d),np.eye(n*d)
                for j in range(h):
                    U=layer(n,d,rng)@U
                    V=layer(n,d,rng)@V
                for t in (0.,.0001,.001):
                    for X in (U,V):
                        X[[0,((n//2)*d)]]=np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])@X[[0,((n//2)*d)]]
                    check(U,V,n,h)
                    total+=1
    print(total,"coherent products with nonuniform controls passed.")
    for h in (1,2,4,8,12):
        assert examples(h,[1]*(2*h+1))==F(2*h,2*h+1)
    print("Uniform conditional shifts saturate the bound at five widths.")
    s=[25-i*i for i in range(-4,5)]
    weights=[i*i for i in s]
    best=examples(4,weights)
    affinity=F(sum(x*y for x,y in zip(s,s[1:])),sum(weights))
    assert best<F(8,9)<affinity
    print("Same two segment tables, achievable 0 and",best,"upper 8/9, affinity",affinity)
    print("h=4, |mean|<=.005 per segment, each tail <=1e-6. Ceiling",
          (8+.01+.024+sqrt(408)*1e-6)/9)
    # The no-wrap condition is essential. For N=4 and +2 convention,
    # two steps of -1 have final recorded displacement +2, not -2.
    S=np.roll(np.eye(4),-1,axis=0)
    assert labels(4)@displacement(S@S,4)==2 and labels(4)@displacement(S,4)==-1
    print("N=4 wrap counterexample retained.")

    from math import comb, factorial
    b=F(186,10000)
    u=F(106,1000)
    def small(x):
        return sum(x**j/factorial(j) for j in range(30))>1000
    assert small(20000*b*b)
    assert small(2*20000*u*u/64)
    ceiling=(8+2*u+24*b+21*b*b)/9
    assert ceiling<F(963,1000)
    tail=F(sum(comb(1000,j)*963**j*37**(1000-j) for j in range(981,1001)),1000**1000)
    assert tail<F(1,1000)
    print('Two 20000-trial calibrations and one 1000-trial endpoint batch.')
    print('If population premises hold, p <=',ceiling,'worst endpoint tail at .963 = %.9f'%float(tail))
