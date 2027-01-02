"""Independent finite spin audit. Direct bit swaps in the zero-magnetization sector.
Site zero is the least significant bit. Python 3, NumPy, SciPy.
"""
from itertools import combinations, permutations, product
import numpy as np
from scipy.optimize import minimize_scalar
from inertia import inertia,terms,data,test
if not __debug__:raise RuntimeError('Enable assertions')

def make_bond(s,i,j):
    flip=((s>>i)^(s>>j))&1
    r=np.searchsorted(s,s^(flip*((1<<i)+(1<<j))))
    h=-np.eye(len(s))/4
    h[np.arange(len(s)),r]+=.5
    return h

def graph(n):
    if n==8:
        v=np.array(list(product((0,1),repeat=3)))
        d=1
    else:
        v=np.array(sorted(set(p for a,b in product((-1,1),repeat=2) for p in permutations((0,a,b)))))
        d=2
    edges=[(i,j) for i,j in combinations(range(n),2) if sum((v[i]-v[j])**2)==d]
    assert len(edges)==(12 if n==8 else 24)
    return v,edges

def sector(n,k):
    return np.array([x for x in range(1<<n) if x.bit_count()==k])

def reduced(x,n,A):
    index=A+[k for k in range(n) if k not in A]
    v=x.reshape((2,)*n).transpose([n-1-i for i in index[::-1]])
    return v.reshape((-1,1<<len(A))).T

def energies(n,g):
    v,edges=graph(n)
    s=sector(n,n//2)
    H=sum(make_bond(s,i,j) for i,j in edges)
    if n==8:
        N2=3*n/4*np.eye(len(s))
        for i,j in combinations(range(n),2):
            bond=make_bond(s,i,j)
            if sum((v[i]-v[j])**2)==2:H+=g*bond
            N2+=2*(-1)**sum(v[i]+v[j])*bond
    E,W=np.linalg.eigh(H)
    m=sector(n,n//2-1)
    ladder=np.zeros((len(m),len(s)))
    for i in range(n):
        nz=np.flatnonzero((s>>i)&1)
        ladder[np.searchsorted(m,s[nz]^(1<<i)),nz]=1
    spin=np.sum((ladder@W[:,:14])**2,axis=0)
    assert spin[0]<1e-16 and E[1]-E[0]>.08
    x=np.zeros(1<<n)
    x[s]=W[:,0]
    single=max(np.linalg.norm((r:=reduced(x,n,[i]))@r.T-np.eye(2)*.5) for i in range(n))
    assert single<1e-11 and np.linalg.norm(H@W[:,0]-E[0]*W[:,0])<1e-10
    if n==8:
        ns=W[:,0]@N2@W[:,0]/n**2
        print(f"{n:2} g={g:.2f} E={E[0]:.7f} gap={E[1]-E[0]:.7f} staggered={ns:.7f} one-site I/2")
        return
    gap1=min(d for d,z in zip(E-E[0],spin) if abs(z-2)<1e-10)
    assert spin[1]<1e-11 and abs(gap1-.3827)<.0001
    print(f"{n:2}  E={E[0]:.7f} gap={E[1]-E[0]:.7f} triplet={gap1:.7f} one-site I/2")
    assert spin[0]<1e-12 and np.sum(E-E[0]<.38)==7
    return x,v,edges


def certified(x,v,edges,A):
    # Floats suggest a candidate. All implications in this function use integers.
    n=len(v)
    coords,bonds=data(n)
    assert v.tolist()==[list(t) for t in coords] and bonds==edges
    assert A==[i for i,(a,b,c) in enumerate(coords) if 100*a+10*b+c>0]
    h=[int(round(a*10**8)) for a in x]
    assert all(y==0 or i.bit_count()==6 for i,y in enumerate(h))
    N=sum(t*t for t in h)
    edge=[(i,j,1) for i,j in edges]
    a=[sum(w*h[b] for b,w in terms(i,edge,43,2)) for i in range(len(h))]
    b=sum(w*y for w,y in zip(a,h))
    r=sum(w*w for w in a)*N-b*b
    assert b<0 and 0<=r and r*10**8<b*b
    M=reduced(np.array(h,dtype=object),n,A)
    R=M@M.T
    assert np.trace(R)==N and type(R[0,0]) is int
    cut=(500**2*R-N*np.eye(64,dtype=object))
    assert inertia(cut.tolist())==16
    pairs=list(combinations(range(6),2))
    edges6=[k for k,(i,j) in enumerate(pairs) if (A[i],A[j]) in edges]
    assert len(edges6)==8
    swaps=[[s^((((s>>i)^(s>>j))&1)*((1<<i)+(1<<j))) for s in range(64)] for i,j in pairs]
    cols=np.array([(R[:,t]-R[t,:]).ravel() for t in swaps],dtype=object)
    G=cols@cols.T
    C=10**6*G-31**2*4*N*N*np.eye(15,dtype=object)
    assert type(C[0,0]) is int
    assert inertia(C[np.ix_(edges6,edges6)].tolist())==0
    assert inertia((C+4*N*N*10**6).tolist())==0
    print("Integer residual angle sine < 1/10000, 48 singular values > 1/500 on candidate.")
    print("Integer Gram bounds for internal edges and zero-sum all-pair coefficients passed.")

def fit(x,v,edges):
    plane=v@np.array([1.,.1,.01])
    A=list(map(int,np.flatnonzero(plane>0)))
    certified(x,v,edges,A)
    M=reduced(x,len(v),A)
    rho=M@M.T
    opp=[v.tolist().index((-v[i]).tolist()) for i in A]
    V=x.reshape((2,)*len(v)).transpose([len(v)-1-i for i in (A+opp)[::-1]]).reshape(64,64).T
    assert np.linalg.norm(V+V.T)<1e-11
    assert np.linalg.matrix_rank(M,tol=1e-9)==48
    pairs=list(combinations(range(len(A)),2))
    bonds=np.array([make_bond(np.arange(64),i,j) for i,j in pairs])
    inside=np.array([(A[i],A[j]) in edges for i,j in pairs])
    W=bonds[inside]
    loc=[(A[i],A[j]) for i,j in pairs if (A[i],A[j]) in edges]
    amps=np.array([(plane[i]+plane[j])/2 for i,j in loc])
    for tag,H in [('uniform',W.sum(0)),('plane midpoint',np.tensordot(amps,W,1))]:
        e,Q=np.linalg.eigh(H)
        e-=e[0]
        X=Q.T@M
        def F(t):
            w=np.exp(-t*e)
            return np.linalg.svd(X*np.sqrt(w/w.sum())[:,None],compute_uv=False).sum()**2
        opt=minimize_scalar(lambda t:-F(t),bounds=(0,10),method='bounded')
        if tag=='uniform':assert abs(F(2.4)-.72138668)<1e-7
        print(f"{tag} at 2.4: {F(2.4):.7f}, numerical local maximum {-opt.fun:.7f} at {opt.x:.5f}")
    for bds in [W,bonds]:
        D=np.array([(rho@H-H@rho).ravel() for H in bds])
        r=np.linalg.svd(D,compute_uv=False)
        assert r[min(len(bds),14)-1]>.03
        if len(bds)==15:assert r[-1]<1.e-10
        print(f"{len(bds)} bond commutators, least nonzero singular value {r[min(len(bds),14)-1]:.7f}")
if __name__=='__main__':
    test()
    for g in (0.,.25,.45,.55,.75):
        energies(8,g)
    fit(*energies(12,0.))
