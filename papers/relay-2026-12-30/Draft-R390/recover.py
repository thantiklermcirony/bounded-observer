"""Exact synthetic response coefficients -> blind inversion on a four-leaf tree.
The solver sees no source matrices, clock scales, edges or hidden signs.
Its data are Taylor coefficients, not a finite sample of outcomes."""
from functools import lru_cache
from fractions import Fraction as Q
from itertools import permutations, combinations
from math import factorial, isqrt
import numpy as np
from scipy import sparse as sp

LEAVES = "ABCD"

@lru_cache(None)
def swap(n,a,b):
    i=np.arange(1<<n,dtype=np.int64)
    s=((i>>a)^(i>>b))&1
    j=i^(s<<a)^(s<<b)
    return sp.csr_matrix((np.ones(len(i),dtype=np.int64),(i,j)),shape=(len(i),len(i)))

def plant(cross):
    # No physical positions. Internal labels 4,5 will never be handed to the solver.
    u=[1,2,3,2]
    v=[2,1,2,3]
    g=[-1,2,-2,1]
    bonds=[(0,4,g[0]),(1,4,g[1]),(2,5,g[2]),(3,5,g[3]),(4,5,cross)]
    n=6
    G=sum(2*w*(swap(12,i,j)+swap(12,i+6,j+6)) for i,j,w in bonds)
    F=[swap(12,a,a+6) for a in range(4)]
    I=sp.identity(4096,dtype=np.int64,format="csr")
    data={}
    def seen(a,b,s,c,kmax):
        # Coefficient of x^k for x=(u_a t)^2 recovered with local reference.
        h=G+s*v[b]*F[b]
        plus=h+c*u[a]*F[a]
        minus=h-c*u[a]*F[a]
        X=I
        result=[Q(1)]
        for k in range(1,kmax+1):
            # Each matrix multiplier has absolute row and column sums below 64.
            assert max(abs(X.data))<2**50
            X=plus@X-X@minus
            assert X.nnz and int(abs(X.data).max())**2*X.nnz < 2**63
            size=int(X.data@X.data)
            result.append(Q((-1)**k*size,4096*factorial(2*k)*u[a]**(2*k)))
        return tuple(result)
    for a,A in enumerate(LEAVES):
        data[A,"idle"]=seen(a,a,0,1,5)
        for c in range(2,5):
            data[A,c]=seen(a,a,0,c,4)
        for b,B in enumerate(LEAVES):
            for s in (-1,1):
                data[A,B,s]=seen(a,b,s,1,3 if a==b else 5)
    return data

def root(x,n):
    assert x>=0
    def rn(t):
        if n==2:r=isqrt(t)
        else:
            r=0
            for bit in reversed(range(t.bit_length()+1)):
                if (r+2**bit)**n<=t:r+=2**bit
        assert r**n==t
        return r
    return Q(rn(x.numerator),rn(x.denominator))

def recovered_mu3(data,A,rate):
    # Quadratic coefficient in c using interpolation in c^2 after division by c^2.
    moments=[]
    for k in range(2,5):
        val=Q(0)
        for i in range(1,k+1):
            y=data[A,"idle" if i==1 else i][k]/(i*i)
            for j in range(1,k+1):
                if j!=i:y*=Q(j*j,j*j-i*i)
            val+=y
        moments.append(val*((-1)**k)*factorial(2*k)*rate**(2*k-2)/4)
    a,b,c=moments
    m1=a*Q(2,3)
    m2=b*Q(2,3)-3*m1**2
    return c*Q(2,3)-15*m1*m2

def check_candidate(bonds,leaf):
    # A single-copy prediction independent of the source's doubled pointer calculation.
    def scaled(i,j,w):
        assert w.denominator==1
        return (2*w.numerator)*swap(6,i,j).toarray()
    H=sum(scaled(*e) for e in bonds)
    X=np.eye(64,dtype=np.int64)[np.arange(64)^(1<<leaf)]
    for _ in range(3):
        assert int(abs(X).max())<10**10 and abs(H).max()<10**4
        X=H@X-X@H
    assert 4096*int(abs(X).max())**2<2**63
    return Q(int((X*X).sum()),64)

def solve(data,verbose=False):
    q={}; rate={}; leaf={}; order={}; J={}
    def even(a,b,k):
        return (data[a,b,1][k]+data[a,b,-1][k])/2-data[a,"idle"][k]
    for a in LEAVES:
        q[a]=root(-Q(15,2)*even(a,a,3)/(data[a,"idle"][2]-Q(2,3)),2)
        odd=data[a,a,1][3]-data[a,a,-1][3]
        leaf[a]=(1 if odd>0 else -1)*root(Q(15,16)*abs(odd)/q[a],3)
    for a,b in permutations(LEAVES,2):
        k=next(i for i in range(6) if even(a,b,i))
        order[a,b]=k-2
        J[a,b]=factorial(2*k)*abs(even(a,b,k))/(16*q[b]**2)
    rate["A"]=Q(1)
    for b in LEAVES[1:]:
        rate[b]=root(J["A",b]/J[b,"A"],2*order["A",b]+4)
    for a,b in permutations(LEAVES,2):
        assert (rate[b]/rate[a])**(2*order[a,b]+4)==J[a,b]/J[b,a]
    for a in LEAVES:
        leaf[a]*=rate[a]
    # Tree with four leaves, no hidden degree-two vertex, no onsite fields.
    cherries=[(a,b) for a,b in combinations(LEAVES,2) if order[a,b]==2]
    assert len(cherries)==2 and len(set(sum(cherries,())))==4
    hidden={a:i+4 for i,ab in enumerate(cherries) for a in ab}
    inner=set()
    for a,b in permutations(LEAVES,2):
        r=order[a,b]
        mass=J[a,b]*rate[a]**(2*r+2)/rate[b]**2
        prod2=mass*Q(4,3*8**r)
        val=prod2/(leaf[a]*leaf[b])**2
        if hidden[a]!=hidden[b]:
            assert r==3
            inner.add(root(val,2))
        else:assert r==2 and val==1
    assert len(inner)==1
    magnitude=inner.pop()
    bangs=[(i,hidden[a],leaf[a]) for i,a in enumerate(LEAVES)]
    observed=[recovered_mu3(data,a,rate[a]) for a in LEAVES]
    predictions={s:[check_candidate(bangs+[(4,5,s*magnitude)],i)
                       for i in range(4)] for s in (-1,1)}
    possible=[s*magnitude for s in (-1,1) if predictions[s]==observed]
    assert len(possible)==1
    if verbose:
        print("Distances",[(a+b,order[a,b]) for a,b in combinations(LEAVES,2)])
        print("Hidden pairs",cherries)
        print("Relative clock rates",*rate.values())
        print("Local bias ratios",*q.values())
        print("Signed leaf strengths",*leaf.values())
        print("Predictions for negative and positive internal edge",
              predictions[-1][0],predictions[1][0])
    print("Recovered internal bond",possible[0],"from leaf A third moment",observed[0])
    return list(rate.values()),list(leaf.values()),possible[0]

if __name__=="__main__":
    for internal in (3,-3):
        inputs=plant(internal)
        ans=solve(inputs,internal>0)
        assert ans==([1,2,3,2],[-1,2,-2,1],internal)
    print("Both internally different networks recovered exactly.")
