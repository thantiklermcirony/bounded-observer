"""Check the reader directly in occupation sectors, then score simulated shots."""
from itertools import product
from math import comb,gcd,sqrt,log,ceil
import numpy as np

rng=np.random.default_rng(538)
def check(a,b):
    np.testing.assert_allclose(a,b,atol=2e-11,rtol=0)
def candidates(d):
    return [(u,v) for u in range(1,d) for v in range(1,d+1-u) if gcd(u,v)==1]
def weights(k):
    return np.array([comb(k,i)/2**k for i in range(k+1)])
def overlap(k):
    x=np.sqrt(weights(k))
    return np.correlate(x,x,"full")[k:]
def grid(m):
    return 2*np.pi*np.array(list(product(range(m),repeat=2)))/m
checks=0
for k in range(1,5):
    m=2*k+1
    theta=grid(m)
    z=np.array(list(product(range(k+1),repeat=2)))
    h=overlap(k)
    amp=np.sqrt(weights(k)[z].prod(axis=1))
    pairs={}
    for i,j in product(range(len(z)),repeat=2):
        pairs.setdefault(tuple(z[i]+z[j]),[]).append((i,j))
    for p,q in candidates(k+2):
        energy=z@np.array([p,q])
        pure=np.outer(amp,amp)
        rho=pure*(energy[:,None]==energy[None,:])
        # Finite-duration averaging over two deliberately unequal weights.
        times=np.array([0.,.8])
        ph=np.exp(-1j*np.outer(energy,times))
        mixture=pure*((ph*[.3,.7])@ph.conj().T)
        arb=rng.normal(size=pure.shape)+1j*rng.normal(size=pure.shape)
        arb=arb@arb.conj().T
        arb=arb/np.trace(arb)
        # Direct contraction of rank-one effects, no predicted mode formula.
        laws=np.zeros((4,len(theta)))
        for block in pairs.values():
            i,j=np.array(block).T
            vec=np.exp(1j*theta@z[i].T)/m
            check(vec.conj().T@vec,np.eye(len(block)))
            for row,state in enumerate([rho,pure,mixture,arb]):
                data=state[np.ix_(i,i)]*state[np.ix_(j,j)]
                laws[row]+=((vec.conj()@data)*vec).sum(axis=1).real
        check(laws.sum(axis=1),1)
        assert laws.min()>-2e-12
        # Pure law equals shared averaging because energy is fixed inside each sector.
        for u,v in product(range(1,k+1),repeat=2):
            signal=laws@np.cos(theta@np.array([v,-u]))
            A=(h[v]*h[u])**2
            d=p*v-q*u
            terms=sum(arb[i,j] for i,j in product(range(len(z)),repeat=2)
                      if tuple(z[j]-z[i])==(v,-u))
            check(signal,[A*(d==0),A,A*abs(.3+.7*np.exp(1j*d*.8))**2,abs(terms)**2])
            checks+=4
print(checks,"moments checked directly, including shared timing, unequal time weights and arbitrary mixed states.")
for d in range(2,24):
    k=2*d*d
    h=overlap(k)
    for p,q in candidates(d):
        assert h[p]*h[q]>.5
        assert h[p]*h[q]>=1-(p*p+q*q)/(k+1)-1e-12
print("All reduced ratios through D=23 exceed the 1/4 mean bound at K=2D^2.")

# Independent derivation of the shot law. Given a time difference, each
# species' relative phase has Fourier coefficients h_j^2. Averaging over
# roots of unity removes exactly the unequal total-energy components.
def trial(d,p,q):
    k=2*d*d
    m=2*k+1
    h=overlap(k)
    labels=candidates(d)
    phase=2*np.pi*np.arange(m)/m
    n=ceil(128*log(d*d/.01))
    radius=sqrt(2*log(2*len(labels)/.01)/n)
    A=np.array([(h[u]*h[v])**2 for u,v in labels])
    def cond(t):
        j=np.arange(1,k+1)
        return (1+2*np.cos((phase[:,None]-t)*j)@(h[1:]**2))/m
    twirl=1+(p+q)*k
    law=np.zeros((m,m))
    for r in range(twirl):
        angle=2*np.pi*r/twirl
        law+=np.outer(cond(p*angle),cond(q*angle))/twirl
    shared=np.outer(cond(0),cond(0))
    for joint in [law,shared]:
        assert joint.min()>-1e-11
        check(joint.sum(),1)
        w=np.maximum(joint.ravel(),0)
        angles=grid(m)
        sample=angles[rng.choice(m*m,n,p=w/w.sum())]
        modes=np.array([(v,-u) for u,v in labels])
        exact=joint.ravel()@np.cos(angles@modes.T)
        check(exact,A if joint is shared else A*np.array([p*v==q*u for u,v in labels]))
        measured=np.cos(sample@modes.T).mean(axis=0)
        keep=[label for label,ok in zip(labels,measured>=A-radius) if ok]
        assert keep==(labels if joint is shared else [(p,q)])
        print("Truth",str(p)+"/"+str(q),"shared" if joint is shared else "independent",
              n,"shots.",len(keep),"of",len(labels),"survive.","Abstain." if len(keep)>1 else "Recovered.")
for pair in candidates(5):
    trial(5,*pair)
print("All simulated independent preparations recovered. Every shared-time control abstained. No experimental data.")

# Check the same-launch and crossed-launch states by explicit partial traces.
k=2
z=np.array(list(product(range(k+1),repeat=2)))
a=np.sqrt(weights(k)[z].prod(axis=1))
D=len(z)
for p,q in [(1,1),(1,2),(2,1)]:
    s=z@np.array([p,q])
    def twirl(v,e):
        return np.outer(v,v)*(e[:,None]==e[None,:])
    pair=twirl(np.kron(a,a),np.add.outer(s,s).ravel())
    rho=twirl(a,s)
    left=np.trace(pair.reshape(D,D,D,D),axis1=1,axis2=3)
    right=np.trace(pair.reshape(D,D,D,D),axis1=0,axis2=2)
    check(left,rho)
    check(right,rho)
    assert np.linalg.norm(pair-np.kron(left,right))>.1
    for u,v in [(1,1),(1,2),(2,1)]:
        mode=np.zeros((D,D))
        for i,j in product(range(D),repeat=2):
            if tuple(z[j]-z[i])==(v,-u):mode[i,j]=1
        obs=np.kron(mode,mode.T)
        A=(overlap(k)[u]*overlap(k)[v])**2
        check(np.trace(obs@pair),A)
        check(np.trace(obs@np.kron(left,right)),A*(p*v==q*u))
        check(np.trace(obs@np.diag(np.diag(np.kron(left,right)))),0)
print("Nine comparisons verified within one launch, across launches, and after erasing occupation coherence.")
