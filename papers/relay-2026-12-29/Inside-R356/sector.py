"""Clock graph with one occupation per copy, no access to other sectors."""
from math import sqrt
import numpy as np


def graph(H):
    # Directly perform the site twirls in the one-particle basis.
    n=H.shape[0]
    I=np.eye(n)
    off=[]
    for i in range(n):
        sign=I-2*np.outer(I[i],I[i])
        off.append((H-sign@H@sign)/2)
    W=np.zeros((n,n))
    for i,Q in enumerate(off):
        for j in range(i):
            sign=I-2*np.outer(I[j],I[j])
            block=(Q-sign@Q@sign)/2
            W[i,j]=W[j,i]=np.vdot(block,block).real/(2*n)
    return W


def run(n):
    r=sqrt(n)
    p=1/r
    q=(1-p)/(n-1)
    d=q/p
    I=np.eye(n)
    A=I[1:]-sqrt(d)*I[0]
    H=A.T@A
    W=graph(H)
    assert np.max(abs(W[1:,1:]))<1e-12
    assert np.max(abs(W[0,1:]-d/n))<1e-12
    t=np.arange(n)*.3
    assert np.max(abs(graph(H+np.diag(t))-W))<1e-12
    # Direct comparison of the least error computed with site phase controls.
    target=(t[:,None]+t)/2*H
    def loss(V):
        tot=0
        for i in range(n):
            C=V-t[i]*H
            sign=I-2*np.outer(I[i],I[i])
            tot+=np.linalg.norm(C@sign-sign@C,'fro')**2/(4*n)
        return tot
    best=loss(target)
    assert abs(best-.5*np.sum(W*(t[:,None]-t)**2))<1e-10
    assert abs(loss(target+np.diag(7*t))-best)<1e-10
    # Compare two-copy field-only weights and stability at a nonzero coupling.
    alpha=1/sqrt(2*n*q)
    beta=sqrt(n-1)*alpha
    R=alpha*(I[0]+I[1]-p-q)[:,None]+beta*(-(I[0]-p)/(n-1)+I[1]-q)[None,:]
    s=1.2
    g=.13
    coeff=(1+g*R/(2*sqrt(s)))**2
    w=s*s*2*d/n+coeff.mean()/2
    print(f'n={n:2d} field c={2*d/n:.8f} ratio={4/n:.6f} '
          f'coupled example weight={w:.8f}')
    if n>5:return
    # Local signs and independently controlled material flips in each occupancy block.
    # Spectator sites are fixed, and only the two endpoint matter qubits enter.
    H2=s*(np.kron(H,I)+np.kron(I,H))
    H2=np.kron(H2,np.eye(4))+np.kron(np.diag((1+g*R/(2*sqrt(s))).ravel()),
                                   np.diag([1.,-1.,-1.,1.]))
    def Ti(K,i):
        residual=K.copy()
        a=np.eye(2)
        X=np.array([[0.,1.],[1.,0.]])
        Z=np.diag([1.,-1.])
        T=np.diag(1-2*I[i])
        for l in [I,T]:
            for v in [I,T]:
                for P in [a,X,Z,X@Z]:
                    mat=np.kron(P,a) if i==0 else np.kron(a,P)
                    U=np.kron(np.kron(l,v),mat)
                    residual -= U@K@U.T/16
        return residual
    both=Ti(Ti(H2,0),1)
    assert abs(np.vdot(both,both).real/(2*len(both))-w)<1e-12


if __name__=='__main__':
    for n in (3,4,5,8,16,32):
        run(n)
    print('Sector twirls and diagonal blindness checked. Coupled direct tests for n=3,4,5.')
