"""Recover the graph from the signed return, independently of a Pauli expansion.
All matrix operations in the polynomial checks are exact Gaussian integers within
the exact range of complex128. Covers masks, coefficient values and graph bounds.
"""
import numpy as np
from itertools import combinations,product
from collections import deque
import math

def labels(n):
    return range(1<<n)

def pairs(n):
    return list(combinations(range(n),2))

def unit(x):
    return [1,1j,-1,-1j][int(x)%4]

def edges(n,coefs):
    ans=set()
    for i in range(n):
        for j in range(i+1,n):
            if any((r>>i)&(r>>j)&1 for r in coefs):ans.add((i,j))
    return ans

def support(H,n):
    # XOR and Walsh labels specify X^x Z^z up to a phase.
    vals=np.arange(1<<n)
    q=np.array([[-1 if (s&t).bit_count()%2 else 1 for t in vals.tolist()]
                for s in vals.tolist()],dtype=float)
    coefs=set()
    for x in [0]+[1<<i for i in range(n)]:
        for z in np.nonzero(q@H[vals^x,vals])[0]:
            coefs.add(x|int(z))
    return edges(n,coefs)

def dist(n,G):
    d=np.full((n,n),1000)
    np.fill_diagonal(d,0)
    for i,j in G:d[i,j]=d[j,i]=1
    for k in range(n):d=np.minimum(d,d[:,k,None]+d[k,None,:])
    return d

def comm(f,g):return f@g-g@f
def sq(m):return (m.conj()*m).real.sum()

def recover(H,n):
    dim=1<<n
    x=np.arange(dim)
    xor=x[:,None]^x[None,:]
    V=np.diag(H.diagonal())
    F=[(xor==(1<<i))*H for i in range(n)]
    assert np.array_equal(H,V+sum(F)) and np.array_equal(H,H.conj().T)
    assert all(np.count_nonzero(f)==dim for f in F)
    assert abs(H).sum(axis=1).max()<=32 and dim<=64
    found={}
    for i in range(n):
        Z=np.diag(1-2*((x>>i)&1))
        u=-1j*comm(H,Z)
        v=-1j*comm(H,u)
        w=-1j*comm(H,v)
        for j in range(i+1,n):
            mask=(1<<i)|(1<<j)
            def P(T):return (xor==mask)*T
            def M(T,k):return (xor&(1<<k)==0)*T
            spectator=w.copy()
            for k in range(n):
                if k!=i and k!=j:spectator=M(spectator,k)
            assert np.array_equal(P(w),spectator-M(spectator,i)-M(spectator,j)+M(M(spectator,i),j))
            assert not np.any(P(u))
            C=comm(F[j],F[i])
            assert np.array_equal(P(v),-2*C@Z)
            if np.any(C):
                assert sq(P(v))==4*sq(C)
                found[i,j]=(4,int(sq(C)))
            else:
                D=comm(F[j],comm(V,F[i]))
                mixed=V.diagonal()[x^mask]-V.diagonal()[x^(1<<i)]-V.diagonal()[x^(1<<j)]+V.diagonal()
                assert np.array_equal(P(w),2j*D@Z)
                assert bool(np.any(mixed))==bool(np.any(D))
                if np.any(D):found[i,j]=(6,-int(sq(D)))
    return found

def subsets(t):
    s=t
    while True:
        yield s
        if not s:break
        s=(s-1)&t

def reduced(H,n):
    # Multiplicative inclusion-exclusion, here with phases in {1,i,-1,-i}.
    p={0:1}
    for R in range(1,1<<n):
        i=R&-R
        b=1
        for x in subsets(R^i):
            z=H[x^i,x]
            z=z/abs(z)
            b*=z if ((R^i)^x).bit_count()%2==0 else z.conjugate()
        p[R]=b
    g=np.array([math.prod(p[r] for r in subsets(x)) for x in labels(n)])
    return g.conjugate()[:,None]*H*g[None,:]

def build(n,diags,phases,mags):
    M=np.zeros((1<<n,1<<n),complex)
    for x in labels(n):
        M[x,x]=sum(c for r,c in diags if r&x==r)
        for i in range(n):
            if x>>i&1:continue
            a=1+sum(c for k,r,c in mags if k==i and r&x==r)
            arg=sum(c for k,r,c in phases if k==i and r&x==r)
            M[x^(1<<i),x]=a*unit(arg)
            M[x,x^(1<<i)]=a*unit(-arg)
    return M

def examples():
    yield 3,build(3,[],[],[(0,6,3)]) # forced triangle above the star
    yield 4,build(4,[],[(0,14,2),(1,13,2)],[]) # phase square
    yield 4,build(4,[(3,1),(6,-1),(12,1)],[],[])
    yield 4,build(4,[],[],[])
    rng=np.random.default_rng(587)
    for n in (3,4,5,6):
        draw=lambda m:int(rng.integers(m))
        for _ in range(20):
            diags=[(draw(1<<n),1-2*draw(2)) for _ in range(draw(4))]
            def terms(count):
                for _ in range(count):
                    i=draw(n)
                    yield (i,draw(1<<n)&~(1<<i),1+draw(3))
            yield n,build(n,diags,list(terms(draw(6))),list(terms(draw(4))))

def main():
    rng=np.random.default_rng(3287)
    counts=[0,0,0];excess=0;raw=0
    for k,(n,H) in enumerate(examples(),1):
        witness=recover(H,n)
        G=set(witness)
        d=dist(n,G)
        reduced0=reduced(H,n)
        if k<=4:print('case',k,'raw coefficients (power, numerator)',witness,'reduced support',sorted(support(reduced0,n)))
        for i,j in pairs(n):counts[{4:0,6:1,0:2}[witness.get((i,j),(0,0))[0]]]+=1
        for _ in range(5):
            g=np.array([unit(v) for v in rng.integers(4,size=1<<n)])
            M=g.conjugate()[:,None]*H*g[None,:]
            assert recover(M,n)==witness
            ink=support(M,n)
            assert G<=ink
            raw+=any(d[i,j]>4 for i,j in ink)
            R=reduced(M,n)
            assert np.array_equal(R,reduced0)
            T=support(R,n)
            assert G<=T and all(d[i,j]<=4 for i,j in T)
            excess+=T!=G
            if k==1:assert T==set(pairs(3))
            if k==3:assert T=={(0,1),(1,2),(2,3)}
            if k==4:assert T==set()
    print('models',k,'random phase charts',5*k,'order 4, order 6, absent',*counts)
    print('raw charts outside fourth power',raw,'reduced charts with extra pairs',excess)
    print('order 4 numerator divided by 2^n, order 6 by 9*2^n')
    assert min(counts)>0 and raw>0 and excess>0

if __name__=='__main__':main()
