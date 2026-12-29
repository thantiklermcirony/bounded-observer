"""Two-copy comparisons with no common choice of single-site axes."""
from itertools import product
from math import prod
import numpy as np

def hs(H):
    return np.vdot(H,H).real/H.shape[0]

def local(d):
    mats=[np.eye(d)]
    for j in range(1,d):
        for i in range(j):
            a=np.zeros((d,d));a[i,j]=1
            mats.extend([a+a.T,1j*(a-a.T)])
        mats.append(np.diag([1]*j+[-j]+[0]*(d-j-1)))
    return [A/np.sqrt(hs(A)) for A in mats]

def basis(dims):
    result=[]
    for labels in product(*(enumerate(local(d)) for d in dims)):
        A=1;t=0
        for i,(a,b) in enumerate(labels):
            A=np.kron(A,b)
            if a:t+=1<<i
        result.append((t,A))
    return result

def weights(H,E,n):
    w=np.zeros(2**n)
    for t,A in E:
        w[t]+=(np.vdot(A,H).real/H.shape[0])**2
    assert abs(w.sum()-hs(H))<1e-9
    return w

def probes(dims):
    n=len(dims);d=prod(dims);D=d*d
    signs=np.array(list(product([-1,1],repeat=n)))
    ps=[np.eye(D)]*len(signs)
    for i in range(n):
        S=np.eye(D).reshape(dims+dims+(D,)).swapaxes(i,i+n).reshape(D,D)
        for j,s in enumerate(signs):
            ps[j]=(ps[j]+s[i]*S@ps[j])/2
    assert np.allclose(sum(ps),np.eye(D))
    return signs,ps

def statistics(A,dims,init,leading=True):
    s,P=init
    left=np.array([p@A for p in P]).reshape(len(P),-1)
    right=np.array([A@p for p in P]).reshape(len(P),-1)
    weights=(left.conj()@right.T).real/len(A)
    assert weights.min()>-1e-10
    flip=s[:,None,:]!=s[None,:,:]
    z=np.where(flip,1,s[:,None,:]*np.array(dims)-1)
    parity=np.logical_xor.reduce(flip,axis=-1)
    C={};D={}
    for t in range(1,1<<len(dims)):
        sites=[j for j in range(len(dims)) if t>>j&1]
        D[t]=np.sum(weights*parity*np.prod(z[:,:,sites],axis=-1))
        for j in sites:
            rest=[v for v in sites if v!=j]
            y=np.sum(weights*flip[:,:,j]*np.prod(z[:,:,rest],axis=-1))
            if leading and j in sites[1:]:assert abs(y-C[t])<1e-8
            if j==sites[0]:C[t]=y
    return C,D

def superset(w,t):
    return sum(w[v] for v in range(len(w)) if (v&t)==t)

def invert(C,t):
    return sum((-1)**((v^t).bit_count())*c for v,c in C.items() if v&t==t)

def pair(H,G):
    return np.kron(H,np.eye(len(H)))+np.kron(np.eye(len(H)),G)

def evolve(H,t):
    e,V=np.linalg.eigh(H)
    return (V*np.exp(-1j*e*t))@V.conj().T

def random_tests():
    rng=np.random.default_rng(501)
    for dims in [(2,2),(2,3),(2,2,2),(2,3,2),(2,2,2,2)]:
        n=len(dims);E=basis(dims); ps=probes(dims)
        def sample():
            return sum(A*b for (_,A),b in zip(E,rng.normal(size=len(E))))/prod(dims)
        for k in range(4):
            H=sample()
            G=H if k%2==0 else sample()
            C,D=statistics(pair(H,G),dims,ps)
            mean=(weights(H,E,n)+weights(G,E,n))/2
            diff=weights(H-G,E,n)/2
            mean[0]=diff[0]=0
            for t in C:
                if t.bit_count()==1:mean[t]=diff[t]
            for t in C:
                assert abs(C[t]-superset(mean,t))<1e-10
                assert abs(D[t]-superset(diff,t))<1e-10
                assert abs(invert(C,t)-mean[t])<1e-10
                assert abs(invert(D,t)-diff[t])<1e-10
        print("Matched/mismatched generators; all orientations and recovered weights",dims)

def clocks():
    from twins import h
    dims=(2,2,2)
    ps=probes(dims)
    for q in (-1,1):
        H=h(q)
        G=pair(H,H)
        C,D=statistics(G,dims,ps)
        assert max(abs(v) for v in D.values())<1e-11
        assert np.allclose([C[5],C[7]],[(q+1)/2]*2)
        print(f"q={q:+d} slopes after dividing by t^2, T=13 and T=123: {C[5]:.4f} {C[7]:.4f}")
        for t in (.125,.25,.5):
            M=evolve(H,t)
            C,D=statistics(np.kron(M,M),dims,ps,False)
            print(f"t = {t:5.3f} unscaled scores: {C[5]:.8f} {C[7]:.8f}")
    _,X,_,Z=local(2)
    I=np.eye(2)
    V=np.kron(X,np.kron(X,X))
    W=(np.kron(X,np.kron(X,I))+np.kron(X,np.kron(I,X))+np.kron(I,np.kron(X,X)))/np.sqrt(2)
    C,_=statistics(pair(V,V),dims,ps)
    D,_=statistics(pair(W,W),dims,ps)
    assert np.allclose([C[t] for t in range(1,8)],[1]*7)
    assert np.allclose([D[t] for t in range(1,8)],[1,1,.5,1,.5,.5,0])
    print("Three-site term vs three pairs: single change rates identical, joint score 1 vs 0.")

if __name__=="__main__":
    random_tests()
    clocks()
