"""R579 support conversion checks, finite examples and exact ladder obstruction."""
import itertools
import math
import numpy as np
from numpy.linalg import norm

rng = np.random.default_rng(57981)

def adj(x):
    return x.conj().T

def tensor(*args):
    out = np.ones((1,1))
    for a in args:
        out = np.kron(out,a)
    return out

def frame(n,r):
    v = rng.normal(size=(n,r))+1j*rng.normal(size=(n,r))
    return np.linalg.qr(v)[0]

def proj(v):
    return v@adj(v)

def word(h,times,states):
    f = np.eye(len(h))
    for t,s in zip(times,states):
        f = f@(np.exp(t*h)[:,None]*s)
    return np.trace(f)

def ladder():
    for b in range(2,32):
        pairs = list(itertools.product([0,1],range(b)))
        U = {ij:ij for ij in pairs}
        for j in range(b-1):
            left,right = (1,j),(0,j+1)
            U[left],U[right] = right,left
        assert set(U.values())==set(pairs)
        assert all(sum(x)==sum(U[x]) for x in pairs)
        k = 0
        for n in range(1,b):
            y,k = U[1,k]
            assert (y,k)==(0,n)
        assert U[1,k]==(1,b-1)
        # Total energy b rules out a further complete conversion.
        # Memory word G_j/G_0 is the jth power of the energy-word ratio exp(t).
        for t in [-.03,.01]:
            assert abs(math.exp(t*(b-1))-math.exp(t)**(b-1))<1e-12
    print("30 finite ladders reach exactly b-1 transfers with rank-one memory")

def words():
    h = np.array([0.,1.,2.,3.])
    k = np.array([-.5,.25,.25])
    T = (h[:,None]+k[None,:]).ravel()
    W = np.diag(np.exp(1j*rng.normal(size=4)))
    C = np.eye(3,dtype=complex)
    C[1:,1:] = frame(2,2)
    U = tensor(W,C)
    assert norm(U*T-T[:,None]*U)<1e-12
    P = [proj(frame(4,n)) for n in [1,2,3]]
    Q = [W@x@adj(W) for x in P]
    R = proj(frame(3,2))
    R2 = C@R@adj(C)
    assert norm(R2-R)>.01
    for a,b in zip(P,Q):
        assert norm(U@tensor(a,R)@adj(U)-tensor(b,R2))<1e-12
    for _ in range(180):
        m = int(rng.integers(1,7))
        labels = rng.integers(0,3,size=m)
        ts = rng.normal(size=m)*.04
        pp = [P[j] for j in labels]
        qq = [Q[j] for j in labels]
        a = word(h,ts,pp)
        b = word(h,ts,qq)
        joint = word(T,ts,[tensor(x,R) for x in pp])
        joint2 = word(T,ts,[tensor(x,R2) for x in qq])
        assert abs(a-b)+abs(joint-joint2)<1e-11
        assert abs(joint-a*word(k,ts,[R]*m))<1e-11
    T2 = (h[:,None,None]+h[None,:,None]+k[None,None,:]).ravel()
    for _ in range(16):
        ts = rng.normal(size=4)*.04
        pp = [P[1]]*4
        joint = word(T2,ts,[tensor(x,x,np.eye(3)) for x in pp])
        assert abs(joint-word(h,ts,pp)**2*word(k,ts,[np.eye(3)]*4))<1e-11
    print("180 mixed noncommuting projection words and 16 collective word factorizations passed")
    p = proj(np.array([[1,0],[1,0],[0,1],[0,1]])/np.sqrt(2))
    q = proj(np.array([[1,0],[0,1],[1,0],[0,1]])/np.sqrt(2))
    assert np.allclose(np.diag(p),np.diag(q))
    a,b = [np.trace((h[:,None]*x)@(h[:,None]*x)) for x in [p,q]]
    assert abs(a-6.5)+abs(b-5)<1e-12
    print("Equal energy laws, distinct second mixed words: %.1f and %.1f"%(a,b))

def precision():
    for x in np.linspace(.001,1.5,500):
        v,w = [np.array([np.cos(t),np.sin(t)]) for t in [np.pi/4+x/2,np.pi/4-x/2]]
        assert abs(abs(v[1]**2-w[1]**2)-np.sqrt(max(0,1-(v@w)**2)))<1e-10
    print("500 square-root leakage saturators passed")
    n,d,r,k = 3,2,2,1
    h = np.array([0.,1.,2.])
    a = np.array([0.,1.])
    T = (h[:,None,None]+h[None,:,None]+a[None,None,:]).ravel()
    for _ in range(120):
        U = np.zeros((len(T),len(T)),dtype=complex)
        for energy in np.unique(T):
            indices = np.flatnonzero(T==energy)
            U[np.ix_(indices,indices)] = frame(len(indices),len(indices))
        p = proj(frame(n,r))
        R = proj(frame(d,k))
        q = proj(frame(n,r))
        src = tensor(p,p,R)
        A = U@src@adj(U)
        D = tensor(q,q,np.eye(d))
        den = r*r*k
        delta = np.trace((np.eye(len(T))-D)@A).real/den
        assert 0<=delta<=1+1e-12
        for cut in np.unique(T):
            event = T>=cut
            P = np.diag(src).real[event].sum()/den
            Q = np.diag(D).real[event].sum()/(r*r*d)
            assert np.sqrt(max(0,P))<=np.sqrt(max(0,d*Q/k))+np.sqrt(delta)+1e-12
    print("120 two-record energy-conserving gates passed every upper-tail leakage inequality")

if __name__ == "__main__":
    ladder()
    words()
    precision()
