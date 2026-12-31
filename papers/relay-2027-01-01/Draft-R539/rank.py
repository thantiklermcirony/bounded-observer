"""Tests for Rank.md. No fitted parameters or measured data."""
import numpy as np
from math import comb
from functools import lru_cache
from itertools import product,combinations
from fractions import Fraction as F

def close(x,y):
    np.testing.assert_allclose(x,y,atol=4e-11,rtol=0)

def band(n,w):
    v={0:1}
    for _ in range(n):
        v={i:v.get(i-1,0)+v.get(i+1,0) for i in range(-w,w+1)}
    return v.get(0,0)

@lru_cache(None)
def masks(h,K):
    # Only maximal sets need testing. Nonnegative path counts are monotone.
    ans=[]
    for zero in ([False,True] if not h%2 else [False]):
        cap=(K-int(zero))//2
        if cap<0:continue
        possible=list(range(1 if h%2 else 2,h+1,2))
        for subset in combinations(possible,min(len(possible),cap)):
            s=set(subset)|{-x for x in subset}
            if zero:s.add(0)
            ans.append(s)
    return ans

def brute(n,K):
    # Enumerate all reachable count vectors, merging equal intermediate results.
    m=n//2
    states={(0,)*m+(1,)+(0,)*m}
    transitions=0
    for t in range(1,n):
        ways=set()
        for v in states:
            a=(0,)+v+(0,)
            for allowed in masks(min(t,n-t),K):
                z=tuple(a[i]+a[i+2] if i-m in allowed else 0 for i in range(n+1))
                ways.add(z)
                transitions+=1
        states=ways
    return max(v[m-1]+v[m+1] for v in states),transitions

cases=0
for n in range(2,17,2):
    for K in range(1,n//2+2):
        opt,num=brute(n,K)
        cases+=num
        assert opt==band(n,K-1),(n,K,opt)
        assert (opt==comb(n,n//2))==(K>=n//2+1)
print("All variable symmetric supports through length 16 matched the band.",
      cases,"state-to-mask transitions after merging and removal of dominated choices.")

def response(n,w):
    """Generate a physical input density pair from independent amplitudes and constrained signs."""
    words=np.array(list(product([0,1],repeat=n)))
    N=len(words)
    charge=words.sum(1)
    parity=1-2*(charge%2)
    vectors=(-1.)**(words@words.T)/np.sqrt(N)
    ensemble=[]
    for sign in (1,-1):
        v=vectors[parity==sign]
        rho=(v.T@v)/len(v)*(charge[:,None]==charge)
        ensemble.append(rho)
    D=np.zeros((N,N))
    for i,x in enumerate(words):
        path=np.cumsum(2*x-1)
        if path[-1]==0 and max(abs(path))<=w:
            D[i,N-1-i]=1
    close(D,D.T)
    assert np.all(np.diag(D@D)<=1)
    one=np.eye(N)
    success=sum(np.trace(rho@(one+s*D)) for rho,s in zip(ensemble,(1,-1)))/4
    close(success,.5+band(n,w)/2/N)
    return words,D,success

def maxrank(tab,n):
    peaks=[]
    for t in range(1,n):
        u=tab.reshape(3**t,-1)
        peaks.append(int(np.linalg.matrix_rank(u,tol=1e-9)))
    return max(peaks)

for n in [2,4,6,8]:
    theta=np.array(list(product(range(3),repeat=n)))*2*np.pi/3
    for w in range(n//2+1):
        words,D,prob=response(n,w)
        val=np.zeros(len(theta))
        i,j=np.nonzero(D)
        for x,y in zip(i,j):
            val+=np.cos(theta@(words[x]-words[y]))/len(words)
        # Independently contract probe amplitudes against the binary effect.
        ket=np.exp(1j*theta[:29]@words.T)/np.sqrt(len(words))
        close((ket.conj()*(ket@D)).sum(1),val[:29])
        probtab=np.stack([(1+val)/2,(1-val)/2],axis=1)
        rank=maxrank(probtab,n)
        assert rank==(w+2 if w else 1),(n,w,rank)
        if n==8:print("Eight carriers, width",w,"table rank",rank,
                      "admitted",len(i),"success",F(round(prob*2**(n+1)),2**(n+1)))
    external=np.prod(np.cos(theta),axis=1)
    assert maxrank(np.stack([(1+external)/2,(1-external)/2],axis=1),n)==2
    close(np.mean([np.prod(np.cos(theta+t*2*np.pi/(n+1)),axis=1) for t in range(n+1)],axis=0),val)
print("Three-phase probe ranks verified through n=8. A fixed outside phase reduces rank to two while preserving the full sign score.")

# Test the finite-data inequality on random bounded anti-diagonals.
# Each defines an actual Hermitian contraction by complement exchange.
rng=np.random.default_rng(539)
tested=tight=0
for n in [4,6,8,10]:
    N=2**n
    S=np.array([i.bit_count()==n//2 for i in range(N)])
    path=np.cumsum(2*np.array(list(product([0,1],repeat=n)))-1,axis=1)
    for run in range(40):
        w=int(rng.integers(1,n//2+1))
        center=S&(np.abs(path).max(axis=1)<=w)
        x=np.where(center,.97,0).astype(complex)
        x[:N//2]+=rng.uniform(0,.02,N//2)*np.exp(2j*np.pi*rng.uniform(size=N//2))
        x[N//2:]=x[:N//2][::-1].conj()
        assert abs(x).max()<=1
        eta=.001
        y=x+eta*rng.uniform(0,1,N)*np.exp(2j*np.pi*rng.uniform(size=N))
        mismatch=abs(y[~S]).max()
        spectra=[np.linalg.svd(y.reshape(2**t,-1),compute_uv=False) for t in range(1,n)]
        for K in range(1,n//2+2):
            sigma=max((s[K] if K<len(s) else 0) for s in spectra)
            b=min(1,eta+K*mismatch+sigma)
            strong=S&(abs(x)>b)
            if strong.any():
                assert max(len(set(col)) for col in path[strong,:-1].T)<=K
            C=band(n,K-1)
            assert x[S].real.sum()<=C+b*(int(S.sum())-C)+1e-9
            tight+=int(b<1 and C<int(S.sum()))
            tested+=1
print(tested,"bounded-error table checks.",tight,"gave stricter ceilings than unrestricted access.")
