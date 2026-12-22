"""Check the exact segment-space formula against independent dense ranks and gates."""
from math import pi, sqrt
from itertools import product
import numpy as np
from equilibrium import E, adj, K, thermal, Xclose
from scipy.optimize import brentq

def rank(x):
    return int(np.linalg.matrix_rank(x, tol=2.e-9))

def segment(sequence, q):
    # Build from the prescribed products alone. Columns index the start.
    N=len(sequence)+1
    G=np.eye(N*q,dtype=complex)
    for i in range(N):
        M=E(q)
        for j in range(i+1,N):
            M=sequence[j-1]@M
            a=slice(i*q,(i+1)*q);b=slice(j*q,(j+1)*q)
            G[b,a]=M;G[a,b]=adj(M)
    return G

def minimal(sequence):
    q=len(sequence[0])
    defects=[]
    for T in sequence:
        v,U=np.linalg.eigh(E(q)-T@adj(T))
        assert min(v)>-1.e-11
        defects.append((U[:,v>1.e-10]*np.sqrt(v[v>1.e-10])))
    m=q+sum(C.shape[1] for C in defects)
    F=[E(m)[:,:q]]
    a=q
    for T,C in zip(sequence,defects,strict=True):
        b=a+C.shape[1]
        F.append(F[-1]@adj(T)+E(m)[:,a:b]@adj(C))
        a=b
    X=np.hstack(F)
    G=segment(sequence,q)
    Xclose(G,adj(X)@X)
    assert rank(G)==m
    # Complete the prescribed columns to full unitaries by orthogonal complement.
    Ffull=[np.hstack([f,np.linalg.svd(f,full_matrices=True)[0][:,q:]]) for f in F]
    gates=[adj(y)@x for x,y in zip(Ffull,Ffull[1:])]
    for g in gates:Xclose(g@adj(g),E(m))
    for i in range(len(gates)):
        W=E(m)
        for j in range(i,len(gates)):
            W=gates[j]@W
            Xclose(W[:q,:q],G[(j+1)*q:(j+2)*q,i*q:(i+1)*q])
    return m

def menu():
    I=E(2);Z=np.diag([1.,-1.]);P=np.diag([1.,0.])
    H=np.array([[1,1],[1,-1]])/sqrt(2)
    choices=[I,Z,P,H@P, P@np.diag([1j,1])@H,.5*H]
    cases=0
    for a in product(choices, repeat=3):
        m=minimal(a)
        assert m==2+sum(rank(I-g@adj(g)) for g in a)
        cases+=1
    print(cases,'ordered three-link qubit schedules passed')
    for a,b in (([Z,H,I],[I,I,H]),([Z,P,H],[P,H@P,H]),([.5*H]*3,[.5*I]*3)):
        seq=[np.block([[K(l,I),np.zeros((4,4))],[np.zeros((4,4)),K(I,r)]])
             for l,r in zip(a,b,strict=True)]
        m=minimal(seq)
        assert m==8+2*sum(rank(I-g@adj(g)) for g in a+b)
        print('two-rail ambient dimension',m,'D=%.2f'%(m/4))
    # Same endpoint contraction, different memory if all segments are requested.
    zero=0*I
    assert minimal([zero,I,I])==4 and minimal([zero]*3)==8
    print('same zero product, segment dimensions 4 and 8')
def sweep():
    print('N D beta50 beta50/N^2')
    for N in (8,32,128,512,2048,8192):
        for D in (2,4,2*N):
            f=lambda t:thermal(N-1,t*N*N,D)[1]-.5
            t=brentq(f,.01,25)
            print(N,D,'%.8g %.7f'%(t*N*N,t))
    for D in [2,4]:
        def f(t):
            k=np.arange(64)
            a=2*np.exp(-t*(k*pi)**2).sum()-1
            b=2*np.exp(-t*((k+.5)*pi)**2).sum()
            return a-(D+1)*b
        r=brentq(f,.05,10)
        print('D',D,'limiting scaled root %.8f'%r)
        assert abs(thermal(8191,r*8192**2,D)[1]-.5)<1.e-4
if __name__=='__main__':
    menu()
    sweep()
