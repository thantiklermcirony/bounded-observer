"""Construct actual sign observables and the two-copy comparison carrier."""
from math import pi,sqrt
from functools import reduce
import numpy as np
from scipy.linalg import expm
from compare import regular,sparse
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
I=np.eye(2)
def clock(lines):
    n=2*len(lines);m=n//2
    d=2**m
    gam=[reduce(np.kron,[Z]*j+[P]+[I]*(m-1-j)) for j in range(m) for P in (X,Y)]
    A=sum(gam[::2])/sqrt(m)
    H=sum(-1j*pi*b/(2*n)*gam[2*i]@gam[2*i+1] for i,b in enumerate(lines))
    def F(t):
        U=expm(1j*t*H)
        return U@A@U.conj().T
    def chk(a,b):
        assert np.max(np.abs(a-b))<1e-10
    chk(A@A,np.eye(d))
    G=[F(j) for j in range(n)]
    C=F(n)
    chk(C,-A)
    for j,u in enumerate(G):
        for k,v in enumerate(G):chk((u@v+v@u)/2,np.eye(d)*(j==k))
    for B in G[1:]:
        chk(np.trace(A@(C+B@C@B))/(2*d),0.)
    h=-np.kron(H,np.eye(d))+np.kron(np.eye(d),H.T)
    pack=A.reshape(-1)/sqrt(d)
    diag=np.diag(h).real
    assert np.allclose(h,np.diag(diag))
    for t in [0,.2,1.3,sqrt(2),2.7,5]:
        chk(np.exp(-1j*t*diag)*pack,F(t).reshape(-1)/sqrt(d))
    grid=np.rint(diag*n/pi).astype(int)
    table={int(b):float(np.sum(abs(pack[grid==b])**2)) for b in set(grid)}
    active={k for k,p in table.items() if p>1e-10}
    assert active==set(lines+[-b for b in lines])
    for k in active:chk(table[k],1/n)
    print(lines,'sign dimension',d,'carrier dimension',d*d,'active',len(active))
    print('  isolated autocorrelation at t=1/2  %.8f'%(np.trace(A@F(.5)).real/d))
    return G
if __name__=='__main__':
    # Choose signed representatives so that the full integer-time observable is identical.
    p=clock(regular)
    q=clock([17,19,-11,7])
    assert np.allclose(p,q)
    print('All eight tick matrices coincide. The continuous paths differ.')
