"""Exact examples, finite mean lower bound, coherent and failure controls."""
from fractions import Fraction as F
import numpy as np

rng=np.random.default_rng(2026194)
def check(a,b):
    assert np.max(abs(np.array(a)-np.array(b)))<1e-9
def D(p,L):
    return p**(L-1)/sum(p**j for j in range(L-1))
def distance(a,b):
    return sum(abs(x-y) for x,y in zip(a,b))/2
def tails(pi):
    return [sum(pi[j:]) for j in range(len(pi)+1)]

for L in range(2,21):
    for i in range(1,21):
        p=F(i,20)
        S=sum(p**j for j in range(L-1))
        pi=[1-p]+[p**j/S for j in range(1,L)]
        post=[v/p for v in pi[1:]]+[F(0)]
        assert sum(pi)==sum(post)==1
        assert distance(pi,post)==D(p,L)
        assert set((a-b) for a,b in zip(tails(pi)[1:-1],tails(post)[1:-1]))=={D(p,L)}
        if L==2: assert D(p,L)==p
        # Full receiver and reservoir swap. Exact energy preservation.
        perm=list(range(2*L))
        for j in range(1,L):perm[j],perm[L+j-1]=L+j-1,j
        assert sorted(perm)==list(range(2*L))
        assert all((j//L+j%L)==(k//L+k%L) for j,k in enumerate(perm))
        assert sum(pi[j] for j in range(L) if perm[j]>=L)==p
print("380 exact finite-reservoir states saturate the bound with an energy-conserving swap.")

for ip in range(1,11):
    p=F(ip,10)
    for k in range(1,21):
        eps=p*F(k,20)
        a=[F(1),p]
        while a[-1] and len(a)<100:
            a.append(p*max(0,a[-1]-eps))
        assert a[-1]==0
        pi=[v-w for v,w in zip(a,a[1:])]
        out=[v/p for v in pi[1:]]+[F(0)]
        assert distance(pi,out)==eps
        assert sum(i*v for i,v in enumerate(pi))==sum(a[1:])
        assert all(t>=0 for t in pi)
        assert eps>=D(p,len(pi))
print("200 exact minimum-mean profiles attained the target error and cost.")
for p in [F(1,4),F(1,2),F(9,10)]:
    for j in range(80):
        assert (1-p)*p**(j+1)/p==(1-p)*p**j
    # Exact sum plus closed-form residual beyond level 79.
    assert sum(j*(1-p)*p**j for j in range(80))+p**80*(80+p/(1-p))==p/(1-p)
print("Geometric infinite-tail controls hold, including the exact remaining mean.")

count=0
for L in range(2,9):
    for rep in range(30):
        sizes=rng.integers(1,4,size=L)
        H=np.repeat(np.arange(L),sizes)
        n=len(H)
        maps=(rng.normal(size=(3,n,n))+1j*rng.normal(size=(3,n,n)))*(H[None,:]>H[:,None])
        R=sum(K.conj().T@K for K in maps)
        maps*=np.sqrt(rng.uniform(.4,1)/np.linalg.eigvalsh(R)[-1])
        def success(rho):
            return sum(K@rho@K.conj().T for K in maps)
        C=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        rho=C@C.conj().T
        rho/=np.trace(rho)
        output=success(rho)
        p=np.trace(output).real
        assert p>0
        post=output/p
        x,y=[np.array([v.diagonal().real[H>=j].sum() for j in range(L+1)])
             for v in (rho,post)]
        eps=max(abs(x-y))
        assert np.max(p*y[:-1]-x[1:])<1e-10
        assert eps+1e-10>=D(p,L)
        assert .5*sum(abs(np.linalg.eigvalsh(post-rho)))+1e-10>=eps
        # Successive operations, including an independent nilpotence witness.
        a,b=rho,post
        mx=0.
        for k in range(L):
            mx=max(mx,abs(np.trace(a-b)))
            a,b=success(a),success(b)
        assert np.linalg.norm(a)<1e-10 and mx+1e-10>=D(p,L)
        count+=1
print(count,"coherent three-Kraus tests with degeneracy, cut bounds and repeated outcomes passed.")
# Chains have length 2 but there are four distinct levels. The long cuts are not chain cuts.
x,y=tails([0,.5,0,.5]),tails([.5,0,.5,0])
assert max(abs(a-b) for a,b in zip(x,y))==.5<D(1.,2)
assert .5>D(1.,4)
print("Two disjoint drops. Chain-cut change 1, maximum ordinary energy-tail change 0.5.")
