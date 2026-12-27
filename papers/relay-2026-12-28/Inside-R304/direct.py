"""R304. Independent check of the actual 70-column echo and an arbitrary superposition.
Only NumPy needed. Use the fixed-point proof for threshold signs."""
import itertools
import math
import numpy as np
from clockwork import envelope

def basis(w):
    return np.array([i for i in range(256) if i.bit_count()==w])


def gate(w):
    words=basis(w)
    H=np.zeros((len(words),len(words)))
    V=np.zeros(len(words))
    c=np.sqrt([2,3,5,7,11,13,17,19])%1
    for m,b in enumerate(words):
        for i in range(8):
            if not ((b>>i)&1):
                continue
            H[m,m]+=.8*c[i]
            V[m]+=1.3*((b>>((i+1)%8))&1)
            for sign,step in itertools.product((-1,1),(1,2)):
                k=(i+sign*step)%8
                if not (b>>k)&1:
                    H[m,np.searchsorted(words,b^(1<<i)^(1<<k))]=1 if step==1 else .6
    assert np.array_equal(H,H.T)
    d,R=np.linalg.eigh(H)
    U=np.linalg.matrix_power(((R*np.exp(-1j*d))@R.T)*np.exp(-1j*V),32)
    assert np.linalg.norm(U.conj().T@U-np.eye(len(d)))<1.e-10
    return U


def direct(N):
    # Row for each word of weight four on eight sites plus N light slots.
    # Apply the actual gate, then swap (not just extract) in each traversal.
    words=np.array(sorted(sum(1<<x for x in loc) for loc in itertools.combinations(range(N+8),4)))
    length=len(words)
    assert length==math.comb(N+8,4)
    data=[]
    for w in range(1,5):
        active=basis(w)
        rows=np.flatnonzero(np.isin(words%256,active)).reshape(-1,len(active))
        assert np.all(words[rows]%256==active[None,:])
        data.append((rows,gate(w)))
    swaps=[]
    for j in range(N):
        b,c=j%8,j+8
        xor=((words>>b)^(words>>c))&1
        v=words^(xor*((1<<b)+(1<<c)))
        idx=np.searchsorted(words,v)
        assert np.all(words[idx]==v)
        swaps.append(idx)
    charges=np.array([int(x>>8).bit_count() for x in words])
    def verify(data,j):
        assert np.linalg.norm(data[~np.isin(charges,list(envelope(j)))]) < 1.e-9
    def evolve(X,back=False,start=None):
        X=X.copy()
        for j,p in enumerate(swaps[::-1] if back else swaps,1):
            if back:
                X=X[p]
            for rows,M in data:
                X[rows]=(M.conj().T if back else M) @ X[rows]
            if not back:
                X=X[p]
            if start is not None:
                verify(X,start+j)
        return X
    blank=(words<256)
    done=(words%256==0)
    k=70
    I=np.eye(k)
    X=np.zeros((length,k),complex)
    X[blank,:]=I
    verify(X,0)
    D=evolve(X,start=0)
    A=D[done]
    G=A.conj().T@A
    lam,R=np.linalg.eigh(G)
    print("Packets",N,"dimension",length,"worst empty probability %.8f"%lam[0])
    assert np.linalg.norm(evolve(D,True)-X)<1.e-9
    if N==15:
        assert .229617<lam[0]<.229618
        return
    assert .265993<lam[0]<.265994
    # Complete 70 good columns by another 70 orthogonal vectors.
    B=(A@R/np.sqrt(lam))@R.conj().T
    candidates=np.eye(len(B),k)
    C=np.linalg.qr(candidates-B@(B.conj().T@candidates),mode='reduced')[0]
    F=(R*(.5/np.sqrt(lam)))@R.conj().T
    S=(R*np.sqrt(1-.25/lam))@R.conj().T
    J=B@F+C@S
    for dif in (J.conj().T@J-I,A.conj().T@J-.5*I):
        assert np.linalg.norm(dif)<1.e-10
    # Light-only phases at the middle boundaries.
    D[done]-=2*J@(J.conj().T@D[done])
    verify(D,17)
    D=evolve(D,True,17)
    D[~blank]*=-1
    verify(D,34)
    D=evolve(D,start=34)
    Z=np.zeros_like(D)
    Z[done]=J
    assert np.linalg.norm(D-Z)<1.e-9
    # Decode by a unitary completion on the four-occupied light space.
    # For testing, compute the 70 target rows and norm of the orthogonal leakage.
    target=J.conj().T@D[done]
    assert np.linalg.norm(target-I)<1.e-9
    assert np.linalg.norm(D[~done])<1.e-9
    z=np.arange(1,k+1)*np.exp(1j*np.arange(k)**2)
    z=z/np.linalg.norm(z)
    assert np.linalg.norm(D@z-Z@z)<1.e-9
    print("Two light phases, true swaps in reverse, all columns and coherent test < 1e-9 norm error")


if __name__=='__main__':
    for n in (15,16):
        direct(n)
