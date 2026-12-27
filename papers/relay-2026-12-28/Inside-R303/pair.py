"""Fixed point effects for survival of the body. See Pair.md for error bounds."""
import numpy as np
from math import isqrt
from reader import Q, beat, sites
from adaptive import h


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



def no_flash(U):
    """All empty-to-empty restrictions have smallest singular value > 1/10000.
    Floating solver only proposes an integer matrix. Acceptance uses integers."""
    b = np.array(sites(4))
    legs = [np.flatnonzero((b>>j)&1 == 0) for j in range(8)]
    R,J = (np.asarray(z,dtype=object) for z in U)
    first = (R[legs[0]]**2+J[legs[0]]**2).sum(axis=0)
    assert int(first.min()) * 100 > S*S
    B = 10**8
    maxnorm = 0
    for j in range(8):
        idx = np.ix_(legs[j],legs[j-1])
        X,Y = R[idx],J[idx]
        rev = np.linalg.inv((X.astype(float)+1j*Y.astype(float))/S)
        V,W = [np.asarray(np.rint(v*B),dtype=np.int64).astype(object)
               for v in (rev.real,rev.imag)]
        L = (V*V+W*W).sum()
        assert L < (4000*B)**2
        maxnorm = max(maxnorm,isqrt(int(L))+1)
        G = V@X-W@Y-B*S*np.eye(35,dtype=object)
        H = V@Y+W@X
        assert 100*(G*G+H*H).sum() < (B*S)**2
    print("70 first vacuum probabilities > 1/200 and eight steps with singular minimum > 1/10000")
    print("All proposed inverse Frobenius norms below", (maxnorm+B-1)//B)

def run():
    U = {}
    E = {0:np.zeros((2,1,1),dtype=np.int64)}
    P = {}
    for w in range(1,5):
        U[w] = np.stack([np.asarray(z*S//Q,dtype=np.int64) for z in beat(w)])
        I = np.eye(len(sites(w)),dtype=np.int64)
        E[w] = np.stack([I*S,I*0])
        labels = np.array(sites(w))
        for j in range(8):
            J = np.flatnonzero((labels>>j)&1)
            P[w,j] = np.flatnonzero(((labels>>j)&1)==0), J, np.searchsorted(sites(w-1),labels[J]-2**j)
    assert np.max(abs(mult(dagger(U[4]),U[4])-E[4])) < 100
    no_flash(U[4])
    ids = [sites(4).index(i) for i in (85,170)]
    print("Upper bounds, 0246 and 1357 averaged, all basis starts worst case, all vectors worst case")
    for t in range(1,193):
        # Backwards, first remove port seven. Only report multiples of eight.
        for w in range(4,0,-1):
            z,f,g = P[w,(-t)%8]
            C = np.zeros_like(E[w])
            C[:,z[:,None],z] = E[w][:,z[:,None],z]
            C[:,f[:,None],f] = E[w-1][:,g[:,None],g]
            E[w] = mult(dagger(U[w]),mult(C,U[w]))
        if t in (48,72,96,120,144,168,192):
            err = 500*t
            diag = np.diag(E[4][0])
            fro = isqrt(sum(int(x)**2 for x in E[4].flat))+1
            vals = [(sum(int(x) for x in diag[ids])+1)//2,int(diag.max()),fro]
            caps = [v+err for v in vals]
            print(t,*caps,"/",S)
            print("  P(error) <=",*[f"{x/S:.10g}" for x in caps])
            print("  bits >=",*[f"{1-h(min(x/S,.5)):.9f}" for x in caps])
            if t == 192:
                assert 1000*caps[2] < 112*S and 1000*caps[1] < 14*S and 100*caps[0] < S
                assert all(100*(isqrt(sum(int(x)**2 for x in E[j].flat))+1+err) < 12*S for j in range(1,5))
                print("  all weights",*[isqrt(sum(int(x)**2 for x in E[j].flat))+1+err for j in range(1,5)])

if __name__ == '__main__':
    run()
