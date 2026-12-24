"""Finite sensitivity and sharpness checks. Python 3.10+, NumPy."""
from fractions import Fraction as F
from math import comb, sqrt
import numpy as np


def close(a,b,tol=3e-10):
    assert np.max(np.abs(a-b)) < tol


def trace_norm(a):
    return np.linalg.svd(a,compute_uv=False).sum()


def root(a):
    s,V = np.linalg.eigh(a)
    assert min(s)>-1e-12
    return (V*np.sqrt(np.maximum(s,0)))@V.conj().T


def polar(a):
    v,_,w = np.linalg.svd(a,full_matrices=False)
    return v@w


def check_recovery(h,rank,tilt,spread,seed):
    rng = np.random.default_rng(seed)
    n = h+1
    d = 4
    b = np.array([comb(h,k)/2**h for k in range(n)])
    def random(m):
        return rng.normal(size=(m,d))+1j*rng.normal(size=(m,d))
    def density():
        a = random(rank)
        a[:,rank:] = 0
        return a.conj().T@a/np.linalg.norm(a)**2
    seed = density()
    D = [(1-spread)*seed+spread*density() for _ in range(n)]
    C = sum(w*dk for w,dk in zip(b,D))
    W = np.vstack([sqrt(w)*root(dk) for w,dk in zip(b,D)])
    U = polar(W)
    close(U@root(C),W)
    # The output is a direct sum of mutually orthogonal energy blocks.
    basis = np.linalg.qr(W[:,:rank]+tilt*random(n*d)[:,:rank])[0]
    E = basis@basis.conj().T
    I = np.eye(n*d)
    F0 = I-E
    delta = np.linalg.norm(F0@W)**2 if tilt else 0.
    if not tilt:
        close(F0@W,0.)
    H,G,M = {},{},{}
    err = delta
    for j in range(1,n//2+1):
        z = np.exp(2j*np.pi*j/n)
        phases = z**np.arange(n)
        a = b@phases
        X = W*np.repeat(phases,d)[:,None]
        Y = X-a*W
        close(np.trace(W.conj().T@Y),0.)
        err = max(err,abs(np.linalg.norm(E@X)**2-abs(a)**2))
        M[j] = W.conj().T@Y
        H[j] = U.conj().T@E@Y
        G[j] = W.conj().T@F0@Y
        close(M[j],root(C)@H[j]+G[j])
        assert trace_norm(G[j]) <= sqrt(delta)+1e-10
        assert np.linalg.norm(H[j])**2 <= err+delta+sqrt(delta)+1e-10
    tau = sqrt(err+delta+sqrt(delta))
    states = []
    f = []
    for k in range(n):
        L = h/(n*b[k])
        u,v = L*tau/2,L*sqrt(delta)
        bound = u+sqrt(v+u*u)
        hk,gk = np.zeros_like(C),np.zeros_like(C)
        for j in range(1,n//2+1):
            # The -1 root occurs once when n is even.
            multiplier = (1 if 2*j==n else 2)*np.exp(-2j*np.pi*j*k/n)/(2*n*b[k])
            hk += multiplier*H[j]
            gk += multiplier*G[j]
        gk = gk+gk.conj().T
        close(root(C)@hk+hk.conj().T@root(C)+gk,D[k]-C)
        assert np.linalg.norm(hk) <= u+1e-10 and trace_norm(gk)<=v+1e-10
        B = root(C)+hk
        R = B.conj().T@B
        assert np.linalg.norm(root(R)-root(D[k]))**2 <= trace_norm(R-D[k])+1e-9
        T = polar(B)@root(D[k])
        assert np.linalg.norm(T-root(C))<=bound+1e-9
        T *= np.exp(-1j*np.angle(np.vdot(root(C),T)))
        close(T.conj().T@T,D[k])
        f.append(np.vdot(root(C),T).real)
        assert 1-f[-1]<=bound**2/2+1e-10
        states.append(T.reshape(-1))
    states = np.array(states)
    gram = states@states.conj().T
    close(np.diag(gram),1.)
    residual = gram-np.outer(f,f)
    assert np.linalg.eigvalsh(residual)[0]>-1e-10
    assert max(abs(np.diag(residual)))<=2*max(1-x for x in f)+1e-10


def convolve(a,b):
    c = [F(0)]*(len(a)+len(b)-1)
    for j,x in enumerate(a):
        for k,y in enumerate(b):
            c[j+k] += x*y
    return c


def sharp(h,t):
    def binom(m):
        return [F(comb(m,k),2**h) for k in range(m+1)]
    a = binom(h)
    b = convolve([1,-1],binom(h-1))
    j = convolve([1,-2,1],binom(h-2))
    assert sum(a)==1 and sum(b)==sum(j)==0
    assert all(abs(x)<=w and abs(y)<=w for w,x,y in zip(a,b,j))
    coeff = [convolve(b[::-1],b),convolve(a[::-1],j),convolve(j[::-1],a)]
    assert all(2*x+y+z==0 for x,y,z in zip(*coeff))
    G = []
    for sign in (1,-1):
        p = [w+sign*t*x for w,x in zip(a,b)]
        assert min(p)>0 and sum(p)==1
        g = sum(x*x/w for x,w in zip(j,p))
        G.append(g)
        assert sum((w+t*t*x/2)**2/w for x,w in zip(j,p))==1+t**4*g/4
        assert p[0]/a[0]==1+sign*t and p[-1]/a[-1]==1-sign*t
    assert G[0]==G[1]
    e = t**4*G[0]/(4+t**4*G[0])
    e0 = t*t*F(1,h)*F(h-1,h)**(h-1)
    assert 0<e<1 and 0<e0<1
    return float(e),float(e0),1-sqrt(1-float(t*t))


if __name__=="__main__":
    for h in range(1,9):
        for rank in (1,2,4):
            for tilt in (0.,.0002,.16):
                for spread in (.0002,.7):
                    check_recovery(h,rank,tilt,spread,100*h+rank)
    print("PASS 144 matrix cases including singular means, noncommuting blocks and even/odd grids")
    for h in range(2,25):
        for t in (F(1,2),F(1,4),F(1,8),F(1,16)):
            sharp(h,t)
    print("PASS 92 exact rational tag cases, all-angle Laurent cancellation and normalization")
    print("h=16     tilted error     exact-start error     recovery lower bound")
    for m in (2,4,8,16):
        e,e0,gap = sharp(16,F(1,m))
        print(f"t=1/{m:<2}   {e:.9e}   {e0:.9e}       {gap:.9e}")
    L = F(16*65536,17)
    print(f"h=16 largest multiplier {float(L):.6f}, exact-start cap starts below {float(1/L**2):.6e}")
