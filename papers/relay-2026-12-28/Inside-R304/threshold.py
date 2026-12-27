"""R304. Integer bounds. Beat and two-limb routines adapted from R303."""
from math import isqrt
import numpy as np
Q=10**30


def zeros(shape):
    return np.zeros(shape, dtype=object)


def mul(X, Y):
    a, b = X
    c, d = Y
    return (a@c-b@d)//Q, (a@d+b@c)//Q


def power32(X):
    for _ in range(5):
        X = mul(X, X)
    return X


def evolution(H):
    """Scale by 32, use degree 24, square back."""
    assert max(abs(H).sum(1)) <= 16*Q
    a = Q*np.eye(len(H), dtype=object)
    b = zeros(a.shape)
    re, im = a, b
    for r in range(1, 25):
        a, b = (H@b)//(32*r*Q), (-H@a)//(32*r*Q)
        re, im = re+a, im+b
    return power32((re, im))


def sites(w):
    return [s for s in range(256) if s.bit_count() == w]


def beat(w):
    labels = sites(w)
    fields = [isqrt(k*Q*Q) % Q for k in (2, 3, 5, 7, 11, 13, 17, 19)]
    H = zeros((len(labels), len(labels)))
    K = zeros(H.shape)
    for i, x in enumerate(labels):
        for j in range(8):
            if not (x >> j) & 1:
                continue
            H[i, i] += (4*fields[j])//5
            K[i, i] += (13*Q//10)*((x >> ((j+1)%8)) & 1)
            for step in (-2, -1, 1, 2):
                dest = 1 << ((j+step)%8)
                if not dest & x:
                    H[i, labels.index(x - (1 << j) + dest)] = (
                        Q if abs(step) == 1 else 3*Q//5)
    assert (H == H.T).all()
    return power32(mul(evolution(H), evolution(K)))


q = 2**25
S = q*q


def mult(A,B):
    # Each real component of A and B is already scaled by S.
    # Exact floor of each component of AB/S via two 25-bit limbs.
    def split(Z):
        assert all(np.max(abs(W)) < 2*S and W.shape[1]<=70 for W in Z)
        return [(Z[0]//q,Z[1]//q),(Z[0]%q,Z[1]%q)]
    def prod(X,Y):
        r,i = X
        x,y = Y
        return np.stack((r@x-i@y, i@x+r@y))
    a,b = split(A)
    c,d = split(B)
    return prod(a,c) + (prod(a,d)+prod(b,c)+prod(b,d)//q)//q


def dagger(U):
    return np.stack((U[0].T,-U[1].T))




def approx(Z):
    return (Z[0].astype(float)+1j*Z[1].astype(float))/S


def quantize(Z,base):
    return tuple(np.rint(c*base).astype(np.int64).astype(object) for c in (Z.real,Z.imag))


def norm_sq(A,B):
    return int((A*A+B*B).sum())


def injective(U,w):
    # Every no-click step between successive empty-site subspaces.
    labels = np.array(sites(w))
    legs = [np.flatnonzero(((labels>>j)&1)==0) for j in range(8)]
    if w==4:
        X,Y = (z[legs[0]].astype(object) for z in U)
        assert int(((X*X+Y*Y).sum(axis=0)).min())*100>S*S
        print("All 70 first no-emission probabilities above 1/200")
    B = 10**8
    for j in range(8):
        idx = np.ix_(legs[j],legs[j-1])
        X,Y = (z[idx].astype(object) for z in U)
        d = len(X)
        V,W = quantize(np.linalg.inv(approx(U)[idx]),B)
        assert norm_sq(V,W) < (4000*B)**2
        G = V@X-W@Y-B*S*np.eye(d,dtype=object)
        H = V@Y+W@X
        assert 100*norm_sq(G,H) < (B*S)**2
    print("Weight", w, "eight cyclic restrictions: verified least singular values > 1/10000")


def enclose(C,lo,hi):
    # Bounds for the largest eigenvalue of the true nonempty effect,
    # scaled in millionths. C stores a nearby matrix in units 1/S.
    d=len(C[0])
    b=10**10
    m=10**6
    D=approx(C)
    H=(D+D.conj().T)/2
    X,Y=(v.astype(object) for v in C)
    # Strict lower by integer Rayleigh witness.
    t=np.linalg.eigh(H)[1][:,-1]
    a,c=quantize(t,b)
    total=int(a@(X@a-Y@c)+c@(X@c+Y@a))
    assert m*(total-8000*norm_sq(a,c)) > lo*S*norm_sq(a,c)
    # Upper via a rational Gram matrix and a Frobenius residual.
    # The proposed interior point is hi-0.01 in millionths.
    V,W=quantize(np.linalg.cholesky((hi-.01)/m*np.eye(d)-H),b)
    J=100*m
    G=(100*hi-1)*S*b*b*np.eye(d,dtype=object)-J*b*b*X-J*S*(V@V.T+W@W.T)
    L=-J*b*b*Y-J*S*(W@V.T-V@W.T)
    assert norm_sq(G,L) < ((S-J*8000)*b*b)**2 and S>J*8000


def actual(U,t):
    E = {0:np.zeros((2,1,1),dtype=np.int64)}
    for w in range(1,5):
        I = np.eye(len(sites(w)),dtype=np.int64)
        E[w] = np.stack([I*S,I*0])
    for tick in range(t-1,0,-1):
        j=tick%8
        for w in range(4,0,-1):
            labels=np.array(sites(w))
            f=np.flatnonzero((labels>>j)&1)
            g=np.searchsorted(sites(w-1),labels[f]-2**j)
            z=np.flatnonzero(((labels>>j)&1)==0)
            C=np.zeros_like(E[w])
            C[:,z[:,None],z]=E[w][:,z[:,None],z]
            C[:,f[:,None],f]=E[w-1][:,g[:,None],g]
            E[w]=mult(dagger(U[w]),mult(C,U[w]))
    for w in (4,3):
        i=np.flatnonzero((np.array(sites(w))&1)==0)
        yield E[w][:,i[:,None],i]


def run():
    U={w:np.stack([np.asarray(z*S//Q,dtype=np.int64) for z in beat(w)]) for w in range(1,5)}
    for w in (3,4):
        injective(U[w],w)
    print("Open brackets for worst probability of empty body, units 1/1000000")
    for t,bounds in [(15,[268781,229617]),(16,[322219,265993])]:
        for b,(C,lower) in enumerate(zip(actual(U,t),bounds)):
            enclose(C,10**6-lower-1,10**6-lower)
            print("Packets",t,"first bit",b,lower,lower+1)


if __name__=="__main__":
    run()
