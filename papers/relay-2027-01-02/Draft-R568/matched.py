"""Finite reference and measurement checks using direct matrices."""
import numpy as np
from math import sqrt
if not __debug__:raise RuntimeError('Enable assertions')
rng=np.random.default_rng(568)
dag=lambda x:x.conj().T
def close(x,y):
    assert np.linalg.norm(x-y)<2.e-9, np.linalg.norm(x-y)
def herm(d):
    z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    z=z+dag(z)
    z=z-np.trace(z)*np.eye(d)/d
    return z*np.sqrt(d)/np.linalg.norm(z)
def spectral(X):
    a,U=np.linalg.eigh(X)
    return [(s,np.outer(u,u.conj())) for s,u in zip(a,U.T)]
def errors(table,X,Y,rho):
    loss=np.zeros(2)
    for a,b,M in table:
        for k,(m,G) in enumerate(((a,X),(b,Y))):
            T=G-m*np.eye(len(G))
            loss[k]+=np.trace(rho@T@M@T).real
    return loss
def check(A,B,pauli=False):
    d=len(A);I=np.eye(d)
    n=d*d;J=np.eye(n)
    X=np.kron(A,I);Y=np.kron(B,I)
    R=np.kron(I,B.T)
    om=I.reshape(-1)/sqrt(d)
    pure=np.outer(om,om.conj())
    mixed=J/n
    close(R@om,Y@om)
    close(X@R,R@X)
    close((R-Y)@X@om,(X@Y-Y@X)@om)
    v=np.linalg.norm(A@B-B@A)**2/d
    close(np.linalg.norm((R-Y)@X@om)**2,v)
    # The transpose matters for complex Hermitian matrices.
    if not pauli:assert np.linalg.norm((np.kron(I,B)-Y)@om)>.01
    a,b=spectral(A),spectral(B)
    vectors=[np.kron(F,I)@om for _,F in a+b]
    U,s,_=np.linalg.svd(np.stack(vectors,axis=1),full_matrices=False)
    k=sum(s>1e-10)
    assert k<=2*d-1
    P=U[:,:k]@dag(U[:,:k]); Q=J-P
    for col in vectors:close(Q@col,np.zeros_like(col))
    exact=[(x,y,np.kron(F,G.T)) for x,F in a for y,G in b]
    # Split input, retaining the outcome tag for branch checks.
    ordinary=[(x,0,.5*np.kron(F,I)) for x,F in a]+[(0,y,.5*np.kron(G,I)) for y,G in b]
    special=[(x,y,P@M@P) for x,y,M in exact]
    split=special+[(x,y,Q@M@Q) for x,y,M in ordinary]
    close(sum(M for _,_,M in split),J)
    for x,y,M in split:
        assert np.linalg.eigvalsh(M).min()>-1e-10
    close(errors(exact,X,Y,pure),np.zeros(2))
    close(errors(split,X,Y,pure),np.zeros(2))
    for j,L in enumerate([a,b]):
        for z,F in L:
            out=sum(row[2] for row in special if abs(row[j]-z)<1e-10)
            close(out@om,np.kron(F,I)@om)
    close(errors(ordinary,X,Y,mixed),np.array([.5,.5]))
    lost=errors(split,X,Y,mixed)
    bound=max(np.linalg.norm(G,2) for G in [A,B])
    assert max(lost)<=.5+9*k*bound**2/n+1e-9
    for t in [0.,.01,.25,.5,.9,1.]:
        rho=(1-t)*pure+t*mixed
        close(np.trace(rho.reshape(d,d,d,d),axis1=1,axis2=3),I/d)
        close(errors(split,X,Y,rho),t*lost)
        close(errors(exact,X,Y,rho),np.array([0.,2*t]))
        close(np.trace(rho@(X@Y-Y@X)@dag(X@Y-Y@X)),v)
        if pauli:assert max(t*lost)>=.5*t-1e-10
    # Two possible preparations, no label supplied to the device.
    C=1j*(A@B-B@A)
    vals,U=np.linalg.eigh(C)
    H=(U*np.where(vals<0,-1.,1.))@dag(U)
    chi=np.kron(H,I)@om
    close(dag(H)@H,I)
    close(np.trace(np.outer(chi,chi.conj()).reshape(d,d,d,d),axis1=1,axis2=3),I/d)
    close(abs(np.vdot(om,(X@Y-Y@X)@chi)),np.mean(abs(vals)))
    for table in [exact,ordinary,split]:
        em=max(max(errors(table,X,Y,r)) for r in (pure,np.outer(chi,chi.conj())))**.5
        assert np.mean(abs(vals))<=4*em+2*em**2+1.e-10
    fourth=np.mean(vals**4)
    assert np.mean(abs(vals))+1e-10>=v**1.5/sqrt(fourth)
    close(np.linalg.norm((R-Y)@X@om)**2,v)
    ave=np.zeros_like(mixed,dtype=complex)
    for j in range(d):
        for l in range(d):
            W=np.roll(I,j,axis=0)@np.diag(np.exp(2j*np.pi*l*np.arange(d)/d))
            w=np.kron(I,W)@om
            ave+=np.outer(w,w.conj())/n
    close(ave,mixed)
    print('Pauli' if pauli else 'random',d,'rank',k,'order squared',round(v,6),'split tracial costs',*(f'{x:.6f}' for x in lost))
check(np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),True)
for d in (2,3,4,5,6,8):check(herm(d),herm(d))
print('42 mixture cases, 21 two-input bounds and seven full reference averages checked.')
print('The split test uses a feasible comparator. It does not solve a numerical optimization.')
