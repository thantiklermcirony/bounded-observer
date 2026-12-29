"""Three counts and a common rate. No hardware and no external data."""
import numpy as np
from scipy.linalg import expm
from itertools import combinations
from pairs import probes,space,true_h

def frame(m):
    # A spanning set of pure input states and output tests.
    B=np.eye(m,dtype=complex)
    v=list(B)
    for i,j in combinations(range(m),2):
        for z in (1,1j):
            v.append((B[i]+z*B[j])/np.sqrt(2))
    return np.array([np.outer(x,x.conj()) for x in v])

def measure(U,sigma,d,block):
    """Unnormalized probabilities; every outcome outside the block is a miss."""
    m=len(block)
    P=frame(m)
    v=np.kron(P,sigma)
    effects=np.kron(P,np.eye(d))
    idx=[i*d+a for i in block for a in range(d)]
    W=U[np.ix_(idx,idx)]
    R=W@v@W.conj().T
    probs=np.einsum('aij,bji->ab',effects,R).real
    assert probs.min()>-2.e-10 and probs.max()<1+2.e-10
    return probs

def invert(m,probs,t):
    P=frame(m)
    A=P.reshape(m*m,-1).T
    # Input columns and trace-dual measurement rows in row-major order.
    S=np.linalg.solve(A.conj().T,probs)@np.linalg.inv(A)
    J=S.reshape(m,m,m,m).transpose(0,2,1,3).reshape(m*m,m*m)
    v=np.eye(m).flatten()
    Q=np.eye(m*m)-np.outer(v,v)/m
    return Q@J@Q/t**2

def limit(F,sigma):
    m,d,_,_=F.shape
    v=np.eye(m).flatten()
    Q=np.eye(m*m)-np.outer(v,v)/m
    T=F.transpose(0,2,1,3).reshape(m*m,d,d)
    # entry J_ab=tr(F_a sigma F_b^dagger)
    return Q@np.einsum('aij,bji->ab',T@sigma,T.conj().transpose(0,2,1))@Q

def moving(n,G,should_pass):
    d=G.shape[1]
    sigma=np.array([[.6,.1j],[-.1j,.4]])
    times=(.02,.005,.00125)
    counts=[0,0]
    error=np.zeros(len(times))
    second=0
    threshold=1.e-7
    # Anchor sites 0,1. Check every pair of one-particle configurations.
    for k in (1,2):
        basis=space(n,k)
        H=sum(np.kron(A,C) for A,C in zip(probes(n,k),G))
        h=np.linalg.norm(H,2)
        U=[expm(-1j*t*H) for t in times]
        if k==1:
            blocks=sorted(set(tuple(sorted({0,1,i,j})) for i,j in combinations(range(n),2)))
        else:
            blocks=set()
            for w in basis:
                r=next((j for j in range(2,n) if (w>>j)&1),2)
                S={basis.index(1+(1<<r)),basis.index(2+(1<<r)),basis.index(w)}
                blocks.add(tuple(sorted(S)))
            # Bridge all reference choices ar using a fixed spectator at site 2.
            for j in range(2,n):
                blocks.add(tuple(sorted({basis.index(5),basis.index(6),basis.index(1+(1<<j))})))
            blocks=sorted(blocks)
        for ids in blocks:
            m=len(ids)
            assert sum(1 for j in range(n) if any((basis[i]>>j)&1 for i in ids))<=4
            idx=[i*d+a for i in ids for a in range(d)]
            C=limit(H[np.ix_(idx,idx)].reshape(m,d,m,d),sigma)
            vals=np.linalg.eigvalsh(C)
            assert vals[-1]>threshold and vals[0]>-threshold
            second=max(second,vals[-2])
            counts[k-1]+=1
            for it,t in enumerate(times):
                Cest=invert(m,measure(U[it],sigma,d,ids),t)
                e=np.linalg.norm(Cest-C,2)
                b=.5*t*h*h
                assert e<=m*(2*h*b+b*b)+1.e-8
                error[it]=max(error[it],e)
    assert (second<threshold)==should_pass
    assert error[-1]<error[0]/5
    print("Common" if should_pass else "Split ","blocks",counts,"second eigenvalue %.6f"%abs(second),
          "max errors",*[f"{v:.6f}" for v in error])
    if not should_pass:
        assert second>2*error[-1]

def all_differences(E):
    loc=E-E[0]
    return loc@loc.T

def diagonal_check(A,P):
    n=len(A)
    exposures={}
    def field(x):
        return sum(A[i] for i in x)+sum((P[i,j] for i,j in combinations(sorted(x),2)),np.zeros_like(A[0]))
    for k in [1,2,3]:
        items=list(combinations(range(n),k))
        E=np.stack([field(x) for x in items])
        exposures[k]=np.linalg.matrix_rank(all_differences(E),tol=1.e-7)
    if max(exposures[1],exposures[2])>1:
        return False
    if min(exposures[1],exposures[2])==0:
        return True
    for i,j in combinations(range(n),2):
        S=[l for l in range(n) if l!=i and l!=j]
        def diff(x):
            return field([i]+list(x))-field([j]+list(x))
        u=diff([])
        v={l:diff([l]) for l in S}
        def total(l,m):
            z=v[l]+v[m]
            return (z@z+u@u-np.linalg.norm(diff([l,m]))**2)/2
        for l in S:
            if u@u<1.e-8 or v[l]@v[l]<1.e-8:
                continue
            a,b=[m for m in S if l!=m][:2]
            inner=(total(l,a)+total(l,b)-total(a,b))/2
            assert abs(inner-u@v[l])<1.e-8
            return bool(abs((u@u)*(v[l]@v[l])-inner**2)<1.e-7)
    raise AssertionError("No overlapping witness")

def trial_diagonal(n,seed):
    rng=np.random.default_rng(seed)
    for mode in range(6):
        for _ in range(32):
            e=rng.integers(-3,4,n).astype(float)
            p=rng.integers(-3,4,(n,n)).astype(float)
            A=np.outer(e,[1.,0.,0.])
            P=p[:,:,None]*np.array([1.,0.,0.])
            if mode==1: # common spatial pattern, different clock at each count
                P=(e[:,None]+e[None,:])[:,:,None]*np.array([-1.,1.,0.])
            elif mode==2:
                P[:,:,1:]=rng.integers(-3,4,(n,n,2))
            elif mode==3:
                P=-(e[:,None]+e[None,:])[:,:,None]*np.array([1.,0.,0.])
            elif mode==4:
                A[:]=0
            elif mode==5:
                P[:,:,0]=-e[:,None]-e[None,:]
                P[:,:,1]=p
            A+=rng.normal(size=3)
            P+=rng.normal(size=3)
            B=np.array([P[i,j] for i,j in combinations(range(n),2)])
            r=np.linalg.matrix_rank(np.vstack((A-A.mean(0),B-B.mean(0))),tol=1.e-8)
            assert diagonal_check(A,P)==(r<=1)
    return 6*32

if __name__=="__main__":
    n=5
    X=np.array([[0.,1.],[1.,0.]])
    Z=np.diag([1.,-1.])
    G=true_h(n)[:,None,None]*(np.eye(2)+.4*X)
    G[0]+=.2*Z
    moving(n,G,True)
    G[2]+=.7*Z
    moving(n,G,False)
    print("Diagonal tests",sum(trial_diagonal(n,40+n) for n in (5,6,7,8)))
    for k in [1,2,3]:
        T=(2-k)*X+(k-1)*Z
        g2=np.trace(T@T)/2
        assert g2==(5 if k==3 else 1)
        assert np.allclose(expm(-.43j*T).trace()/2,np.cos(.43*np.sqrt(g2)))
        p=np.sin(.43*np.sqrt(g2)/2)**2
        print(f"Count {k}, curvature factor {g2:.0f}, unit-gap flip probability at .43 = {p:.7f}")
