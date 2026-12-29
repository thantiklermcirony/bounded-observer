"""Classify the invisible generators for small exchange experiments."""
import numpy as np
from itertools import product
I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Y=1j*np.array([[0.,-1.],[1.,0.]])
Z=np.diag([1.,-1.])
def kr(a,b):return np.kron(a,b)
def comm(h,x):return 1j*(h@x-x@h)
def inner(a,b):return np.vdot(a,b).real/len(a)

def local_basis(n):
    if n==1:return [X,Y,Z]
    return [kr(a,I) for a in (X,Y,Z)]+[kr(I,a) for a in (X,Y,Z)]

def generator_space(family):
    d=len(family[0])
    B=local_basis(1 if d==2 else 2)
    l=len(B)
    def coord(h):return np.array([inner(h,b) for b in B])
    def local(x):return sum(c*b for c,b in zip(x,B))
    def stack(x):
        Y=[comm(h,x) for h in family]
        common=local(np.mean([coord(y) for y in Y],axis=0))
        return np.concatenate([(y-common).ravel() for y in Y])
    A=np.stack([stack(b) for b in B],axis=1)
    A=np.vstack((A.real,A.imag))
    M=np.stack([np.mean([coord(comm(h,b)) for h in family],axis=0) for b in B],axis=1)
    tests=[A]
    for _ in range(l-1):tests.append(tests[-1]@M)
    _,s,V=np.linalg.svd(np.vstack(tests),full_matrices=False)
    N=V[s<1.e-8]
    x=np.mean([coord(h) for h in family],axis=0)
    invisible=local(N.T@(N@x))
    main=[h-invisible for h in family]
    for row in N:
        for h in main:assert np.linalg.norm(comm(h,local(row)))<1.e-8
    return [local(row) for row in N],main

def unitary(h,t):
    e,V=np.linalg.eigh(h)
    return (V*np.exp(-1j*t*e))@V.T.conj()

def swaps(n):
    d=2**n
    return [np.eye(d*d).reshape((2,)*(2*n)+(d*d,)).swapaxes(i,i+n).reshape(d*d,d*d)
            for i in range(n)]

def picture(h,k,t,S):
    U=kr(unitary(h,t),unitary(k,t))
    return U.conj().T@S@U

def checks():
    isotropic=sum(kr(b,b) for b in (X,Y,Z))
    col=kr(Z,I)+kr(I,Z)
    dimmed=kr(Z,Z)+kr(X,I)
    for name,hs,size in [
           ("one isolated qubit",[Z],3),
           ("parallel pair",[Z,3*Z],1),
           ("nonparallel pair",[Z,2*X],0),
           ("Ising",[kr(Z,Z)],2),
           ("Ising plus transverse field",[dimmed],1),
           ("isotropic and common field",[isotropic+col],3),
           ("anisotropic",[kr(X,X)+2*kr(Y,Y)+3*kr(Z,Z)],0),
           ("common field difference",[isotropic,isotropic+col],1)]:
        N,reduced=generator_space(hs)
        assert len(N)==size
        n=1 if len(hs[0])==2 else 2
        for i,j in product(range(len(hs)),repeat=2):
            for S,t in product(swaps(n),(.23,.75,1.37)):
                a=picture(hs[i],hs[j],t,S)
                b=picture(reduced[i],reduced[j],t,S)
                assert np.allclose(a,b,atol=1.e-10,rtol=0)
        print(name,"invisible traceless dimension",size)
    # A shared real-time process can have noncommuting hidden offsets.
    h=isotropic+col
    k=isotropic+kr(X,I)+kr(I,X)
    assert np.linalg.norm(comm(h,k))>1
    for S in swaps(2):
        assert np.allclose(picture(h,h,.47,S),picture(k,k,.47,S))

def permutation_returns():
    # One exchange on each disjoint pair, one common readout clock.
    F=swaps(1)[0]
    G=[Z,1.25*X,Z,1.25*X]
    t,u=.121,.472
    def W(s):return kr(kr(unitary(G[0],s),unitary(G[1],s)),kr(unitary(G[2],s),unitary(G[3],s)))
    gate=kr(picture(*G[:2],t,F),picture(*G[2:],u,F))
    I4=np.eye(4)
    D=W(u).T.conj()@kr(I4,F)@W(u-t)@kr(F,I4)@W(t)
    assert np.allclose(gate,D)
    from itertools import permutations
    for p in permutations(range(4)):
        P=np.eye(16).reshape((2,2,2,2,16)).transpose((*p,4)).reshape(16,16)
        assert abs(np.trace(P@D)-np.trace(P@gate))<1.e-11
    print("All 24 initial permutations agree with direct branch overlaps.")

if __name__=="__main__":
    checks()
    permutation_returns()
