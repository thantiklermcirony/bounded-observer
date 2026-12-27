"""Check the decision problem in exact charge blocks and finite density matrices."""
import numpy as np
from math import cos,pi,sin,acos,sqrt,ceil,isqrt
import itertools

def c(k):return [0,.5][k] if k<2 else cos(pi/(k+2))
def e(k):return k*k/2
def frontier(t):
    k=int(sqrt(2*t))
    return c(k)+(c(k+1)-c(k))*(t-e(k))/(e(k+1)-e(k))

def budget(p):
    u=2*p-1
    k=max(1,ceil(pi/acos(u)-2-1e-12))
    return e(k-1)+(e(k)-e(k-1))*(u-c(k-1))/(c(k)-c(k-1))

def four(r):
    pairs={i*i+j*j:(i,j) for i in range(isqrt(r)+1) for j in range(isqrt(r-i*i)+1)}
    return next(v+pairs[r-p] for p,v in pairs.items() if r-p in pairs)

def accessible_success(rho,basis,d):
    # Twirl the difference by charge and free reference energy.
    X=rho.copy()*0j
    for i,(s,q,energy) in enumerate(basis):
        for j,(t,r,energy2) in enumerate(basis):
            if s+q==t+r and energy==energy2 and s!=t:
                X[i,j]=rho[i,j]*(2j*d if s>t else -2j*d)
    assert np.max(abs(X-X.conj().T))<1e-12
    return .5+np.sum(abs(np.linalg.eigvalsh(X)))/4

def basis_amps(n,qs,energies):
    return [(s,q,r) for s in [n,-n] for q,r in zip(qs,energies)]
def state(v):
    v=np.array(v,dtype=complex)
    return np.outer(v,v.conj())/(v.conj()@v).real
rng=np.random.default_rng(238)
last=float('inf')
for k in range(1,501):
    slope=(c(k)-c(k-1))/(e(k)-e(k-1))
    assert 0<slope<last
    last=slope
rows=0
for k in range(25):
    r=np.arange(k+1)*2-k
    aux=[four(k*k-int(x*x)) for x in r]
    a=np.sin(pi*(1+np.arange(k+1))/(k+2))
    H=(np.diag(np.ones(k),1)+np.diag(np.ones(k),-1))/2
    assert abs(np.linalg.eigvalsh(H)[-1]-c(k))<1e-12
    assert np.max(abs(H@a-c(k)*a))<1e-12
    for n in [1,7,64,1001]:
        for q,w in zip(r,aux):
            assert (n*int(q))**2+sum((n*z)**2 for z in w)==(k*n)**2
        labels=basis_amps(n,n*r,[k*k]*len(r))
        d=rng.uniform(0,1)
        opt=accessible_success(state(np.kron([1,1],a)),labels,d)
        assert abs(opt-(1+d*c(k))/2)<1e-12
        rows+=1
print(rows,"fixed-energy constructions and charge-block trace norms passed.")
for n in [1,4,12,17]:
    q=[-n,n]
    labels=basis_amps(n,q,[n*n]*2)
    for d in [0,.2,.8,1]:
        assert abs(accessible_success(state([1,1,1,1]),labels,d)-(.5+.25*d))<1e-13
        assert abs(accessible_success(state([1,0,0,1]),labels,d)-(.5+.5*d))<1e-13
    for _ in range(12):
        qs=np.arange(-2*n,2*n+1)
        labels=basis_amps(n,qs,qs**2)
        r=state(rng.normal(size=2)+1j*rng.normal(size=2))
        s=state(rng.normal(size=len(qs))+1j*rng.normal(size=len(qs)))
        assert accessible_success(np.kron(r,s),labels,1)<=.75+1e-12
print("32 paired state checks and 48 random independent circle tests passed.")
print("Fixed charge shells, ideal pulse and granted symmetry-compatible readout")
print(" k     energy      separable success")
for k in [0,1,2,3,4,5,8,10,14,20,31]:
    print("%2d     %6.1f      %.9f"%(k,e(k),.5+.5*c(k)))
print("Target   least separable mean reference coefficient at unit contrast")
for p in [.55,.75,.8,.85,.9,.95,.99,.999]:
    t=budget(p)
    assert abs(.5+.5*frontier(t)-p)<1e-12
    print("%.3f    %.9f"%(p,t))
for _ in range(1000):
    x,y,z=rng.random(3)
    a,b=x*100,y*200
    assert z*frontier(a)+(1-z)*frontier(b) <= frontier(z*a+(1-z)*b)+2e-14
print("1000 convex mixture checks passed.")
