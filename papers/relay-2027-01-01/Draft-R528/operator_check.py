"""Random complex operator checks and overlap tests for the general bound."""
from examples import sides, r, B, one, signed
import numpy as np
rng=np.random.default_rng(6528)
def H(v):
    return v.conj().T
def tr(x):
    t=np.trace(x)
    assert abs(t.imag)<2e-9
    return t.real
def opnorm(x):
    return np.linalg.norm(x,2)
def noise(*dims):
    return rng.normal(size=dims)+1j*rng.normal(size=dims)
def spec(x,fn):
    w,v=np.linalg.eigh(x)
    return (v*fn(w))@H(v)
def root(x):
    return spec(x,lambda w:np.sqrt(np.maximum(w,0)))
def absop(x):
    return spec(x,np.abs)
def ref(n):
    a=noise(n,n)
    return spec(a+H(a),lambda d:np.where(d<0,-1.,1.))
def ens(n,k):
    x=noise(n,k)
    return x/np.linalg.norm(x)

def check(n,m):
    # Include implicit auxiliary resources in the entire laboratory.
    g=2-r
    b=rng.uniform(.005,.995)
    a=1-b
    M=[ref(n) for _ in range(3)]
    D=[M[i]-M[j] for i,j in sides]
    C=[spec(d,lambda w:np.maximum(abs(w)-r,0)) for d in D]
    S=sum(M)
    L=sum(map(absop,D))
    assert opnorm(sum(d@d for d in D)+S@S-9*np.eye(n))<1e-10
    assert opnorm(L)<=B+1e-10
    # Subnormalized pure hidden states for branch zero.
    v=ens(n,rng.integers(1,2*n+1))
    u=v@H(v)
    values=np.array([np.diag(H(v)@d@v).real for d in D])
    y0=np.sum(np.abs(values))
    best=np.argmax(abs(values),axis=0)
    leakage=sum(np.linalg.norm((g*np.eye(n)-C[j])@v[:,i])**2 for i,j in enumerate(best))
    assert leakage<=g*(4-y0)/2+1e-10
    # Arbitrary bipartite pure state on branch one, best Alice replies.
    w=ens(n,m)
    t=w@H(w)
    A=[spec(H(w)@d@w,lambda d:np.where(d<0,-1.,1.)) for d in D] # transposes
    for x in A: assert opnorm(x@x-np.eye(m))<1e-11
    y1=sum(tr(H(w)@d@w@x) for x,d in zip(A,D))
    sos=np.linalg.norm(S@w)**2+sum(np.linalg.norm(d@w-r*w@x)**2 for d,x in zip(D,A))
    assert abs(sos-2*r*(B-y1))<1e-10
    assert sum(np.linalg.norm(c@w)**2 for c in C)<=sos+1e-10
    q0=a*(4-y0)
    q1=b*(B-y1)
    assert min(q0,q1)>=-1e-12
    q0,q1=max(q0,0.),max(q1,0.) # roundoff at exact saturation
    gap=q0+q1
    P,Q=a*u,b*t
    e=(1-tr(absop(P-Q)))/2
    z=tr(root(P)@root(Q))
    amp=np.linalg.norm(root(P)@root(Q),'nuc')
    assert e<=z+1e-9 and z<=amp+1e-9
    assert g*amp <= np.sqrt(b*g*q0/2)+np.sqrt(2*r*a*q1)+2e-7
    assert g*g*e*e <= gap*(b*g/2+2*r*a)+1e-10
    assert a*y0+b*tr(L@u)<=one(b)[1]+1e-10
    assert a*y0+b*y1 <= one(b)[1]+b*B*tr(absop(u-t))/2+1e-10

if __name__=='__main__':
    for n in (2,3,4,5,8,12):
        for m in (1,2,5,9):
            for _ in range(75):
                check(n,m)
    print('1800 complex trials, dimensions 2 to 12 vs 1 to 9')
    print('Operator identities, leakage, trace and amplitude bounds, blind and unequal-state estimates passed.')
