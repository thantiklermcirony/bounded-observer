"""Check complementary pairs, modular aliases, and the pairwise X/Y procedure."""
import numpy as np
from math import pi,gcd,comb,ceil,log
from itertools import product

def close(a,b):
    np.testing.assert_allclose(a,b,atol=2e-11,rtol=0)
def candidates(d):
    return [(u,v) for u in range(1,d) for v in range(1,d+1-u) if gcd(u,v)==1]
def factor(L,x):
    if abs(np.sin(x/2))<1e-13:return 1.
    return (np.sin(L*x/2)/(L*np.sin(x/2)))**2
count=0
for k in range(1,7):
    m=2*k+1
    z=np.array(list(product(range(k+1),repeat=2)))
    theta=2*pi*np.array(list(product(range(m),repeat=2)))/m
    coeff=np.exp(1j*theta@z.T)/m
    close(coeff.conj().T@coeff,np.eye(len(z)))
    b=np.array([comb(k,j)/2**k for j in range(k+1)])
    h=np.correlate(np.sqrt(b),np.sqrt(b),'full')[k:]
    vector=np.sqrt(b[z].prod(axis=1))
    for alpha,beta in [(2*pi/3,2*pi/3),(.413,1.70),(.45,.30)]:
        for L in (1,2,5,8):
            prob=np.zeros(len(theta))
            for d in range(1-L,L):
                state=vector*np.exp(1j*d*(z@np.array([alpha,beta])))
                prob+=(L-abs(d))/L**2*abs(coeff.conj()@state)**2
            close(prob.sum(),1)
            for u,v in product(range(1,k+1),repeat=2):
                close(prob@np.cos(theta@np.array([v,-u])),h[u]*h[v]*factor(L,v*alpha-u*beta))
                count+=1
print(count,"complementary-pair moments checked by direct measurement of the delayed states.")

D=23
labels=candidates(D)
truth=[(1,1),(4,7),(10,13)]
def compatible(a,b,r):
    return [(u,v) for u,v in labels if (v*a-u*b)%r==0]
orders=[3,4,5,7]
counts=[]
for r in [1,3,12,60,420]:
    unique=sum(len(compatible(a,b,r))==1 for a,b in labels)
    line=[len(compatible(a,b,r)) for a,b in truth]
    print("Modulus",r,"survivor counts",line,"unique truths",unique,"of",len(labels))
    counts.append(line)
assert counts==[[171]*3,[45]*3,[5,8,8],[1,1,3],[1]*3]
assert compatible(10,13,60)==[(10,1),(10,7),(10,13)]
for r in range(2,7):
    def orbit(t):
        return sorted(((10*j)%r,(t*j)%r) for j in range(r))
    assert orbit(1)==orbit(7)==orbit(13)
for a,b in labels:
    assert compatible(a,b,420)==[(a,b)]
    assert set.intersection(*(set(compatible(a,b,r)) for r in orders))=={(a,b)}
print("All 171 exact results checked. No maximum order below seven suffices with unlabelled full cycles.")
# Pairwise readout uses independent binomial counts of + outcomes.
rng=np.random.default_rng(538)
m=512*D**2
n=ceil(32*log(2*len(labels)/.01))
def estimate(angle):
    def signed(x):
        return 2*rng.binomial(m,np.clip((1+x)/2,0,1))/m-1
    z=signed(np.cos(angle))+1j*signed(np.sin(angle))
    return np.divide(z,abs(z),out=np.ones_like(z),where=abs(z)>0)
for a,b in truth:
    for common in [False,True]:
        theta=np.zeros(n)
        if not common:
            for r in orders:
                theta+=2*pi/r*(rng.integers(0,r,n)-rng.integers(0,r,n))
        w1=estimate(a*theta)
        w2=estimate(b*theta)
        keep=[(u,v) for u,v in labels if np.real(w1**v*w2.conj()**u).mean()>=5/8]
        assert keep==(labels if common else [(a,b)])
        print("Simulated pairwise",a,b,"shared" if common else "separate",len(keep),"survive.")
print(n,"trials per run,",m,"pairs per species and basis per trial.",4*m*n,"pairs per run.")
print("Ideal controls, generated observations only. Copy cost excludes storing and timing each arm.")
