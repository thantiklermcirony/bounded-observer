"""Independent full occupation basis. Test the cost of using the wrong observable."""
import numpy as np
from itertools import combinations
from pin import system, bounds

def many(L,theta,g,phase):
    states=list(combinations(range(L),L//2))
    ix={v:k for k,v in enumerate(states)}
    occ=np.array([[int(i in v) for i in range(L)] for v in states])
    def hop(r):
        A=np.zeros((len(states),len(states)),complex)
        for j,v in enumerate(states):
            for y in v:
                if (x:=(y+r)%L) in v:continue
                u=tuple(sorted((set(v)-{y})|{x}))
                sign=(-1)**(v.index(y)+u.index(x)+(y+r)//L)
                A[ix[u],j]+=1j*sign/(2*r)
        return A+A.conj().T
    A=hop(1);B=hop(2);D=np.diag(occ[:,0])
    p=np.exp(1j*phase*(occ*np.roll(occ,1,axis=1)).sum(1))
    Y,Z=[p[:,None]*T*p.conj()[None,:] for T in (A,B)]
    E,U=np.linalg.eigh(Y+theta*Z+g*D)
    assert E[1]>E[0]+1.e-9
    C=np.outer(U[:,0],U[:,0].conj())
    M,b=system(C,[Y,Z],D)
    x,_=bounds(M,b,0)
    assert abs(x[1]/x[0]-theta)<1.e-10 and abs(1/x[0]-g)<1.e-10
    M0,b0=system(C,[A,B],D)
    y=np.linalg.solve(M0,b0)
    return x[1]/x[0],y[1]/y[0]

if __name__=='__main__':
    print('Dressed local phase 0.731. True parameter, dressed reading, incorrect bare reading.')
    for L in (6,8,10):
        for t in (0,.5,1):
            x,y=many(L,t,.7,.731)
            print(f'{L:2d}   {t:3.1f}   {abs(x):8.5f}  {y:9.5f}')
            if t==.5: assert abs(y-t)>.01
    # A charge that the pin never couples to.
    Z=np.diag([1.,-1.]);X=np.array([[0.,1.],[1.,0.]])
    A=np.kron(Z,np.eye(2));B=np.kron(np.eye(2),Z);D=np.kron(X,np.eye(2))
    def ground(t):
        _,V=np.linalg.eigh(A+t*B+.5*D)
        return np.outer(V[:,0],V[:,0])
    C=ground(.2)
    assert np.max(abs(C-ground(4.)))<1e-12
    M,b=system(C,[A,B],D)
    assert bounds(M,b,1e-12) is None
    print('Unseen second spin. Identical ground states at coefficients 0.2 and 4. Singular system.')
