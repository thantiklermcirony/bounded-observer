"""Test histories with different work-store policies, including the full record."""
from charged import bd,outer,dag,basis,I,ket,close,phi
import numpy as np
from math import sqrt

def lift(A,E,F,D):
    q=(np.asarray(E)[:,None]+np.arange(2*D+1)).ravel()
    t=(np.asarray(F)[:,None]+np.arange(2*D+1)).ravel()
    return np.kron(A,np.ones((2*D+1,2*D+1)))*((t[:,None]==q)&(D<=q)&(q<=2*D))

def check(D,rng):
    n,m,l=rng.integers(2,9,size=3)
    E,F,G=[rng.integers(0,D+1,size=d) for d in (n,m,l)]
    A=rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
    C=rng.normal(size=(l,m))+1j*rng.normal(size=(l,m))
    U=lift(A,E,F,D)
    close(lift(C,F,G,D)@U,lift(C@A,E,G,D))
    close(dag(U),lift(dag(A),F,E,D))
    H=np.eye(n,dtype=complex)
    P=lift(H,E,E,D)
    W=P.copy()
    for j in range(12):
        V,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
        W=lift(V,E,E,D)@W
        H=V@H
    close(W,lift(H,E,E,D))
    close(dag(W)@W,P)
    x=rng.normal(size=n)+1j*rng.normal(size=n)
    rho=outer(x)*(E[:,None]==E)
    T=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    Q=outer(T[:,0])*(E[:,None]==E)
    y=W@np.kron(rho,outer(ket(2*D+1,D)))@dag(W)
    close(np.trace(y@np.kron(Q,np.eye(2*D+1))),np.trace(H@rho@dag(H)@Q))

def repeat():
    # B reversed. Input energy 2, the two projectors X and Y span charges 2,0.
    z=ket(4,1)
    b=ket(5,2)
    v=np.kron(z,b)
    P=[outer(x) for x in basis(I).T]
    R=[lift(p,bd,bd,2) for p in P]
    same=np.zeros((4,4))
    fresh=same.copy()
    for i,r in enumerate(R):
        u=r@v
        for j,s in enumerate(R):
            same[i,j]=np.linalg.norm(s@u)**2
            fresh[i,j]=sum(np.linalg.norm(s@np.kron(col,b))**2 for col in u.reshape(4,5).T)
    close(same,np.diag([0,.5,.5,0]))
    close(fresh,outer(np.array([0,.5,.5,0])))
    print("Repeat, same store, X Y block")
    print(same[1:3,1:3])
    print("Repeat, fresh store")
    print(fresh[1:3,1:3])
    for r in np.linspace(0,1,11):
        for a in np.linspace(0,2*np.pi,17):
            g=r*np.exp(1j*a)
            # Two conditional environment kets used only on the populated levels.
            T=np.zeros((5,2),complex)
            T[2,0]=1
            T[4]=[g,sqrt(1-r*r)]
            joint=np.zeros_like(same)
            for i,U in enumerate(R):
                branches=np.array([np.kron(np.ones(4),t)*(U@v) for t in T.T])
                for j,V in enumerate(R):
                    joint[i,j]=sum(np.linalg.norm(V@w)**2 for w in branches)
            close(joint,g.real*same+(1-g.real)*fresh)
            close(1-np.trace(joint),(1-g.real)/2)
    print("187 intermediate complex overlaps including a relative phase flip.")

def restricted(rng):
    for p in np.linspace(0,1,21):
        t=2*p-1
        V=np.array([[t,sqrt(1-t*t)],[sqrt(1-t*t),-t]])
        U=np.kron(I,np.kron(outer(ket(2,0)),I)+np.kron(outer(ket(2,1)),V))
        z=U@np.kron(phi(I),ket(2,0))
        P=np.kron(outer(phi(I)),I)
        close(np.vdot(z,P@z),p)
        Q=dag(U)@P@U
        close(Q@z,z)
        for k in range(11):
            R=np.eye(4,dtype=complex)
            if k:R[np.ix_([0,3],[0,3])]=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
            w=[np.kron(outer(x),I)@z for x in R.T]
            f=sum(np.vdot(x,Q@x).real for x in w)
            if k==0:close(f,0.5)
            assert .5-1.e-10<=f<=1+1.e-10
    print("231 compatible complete readings guaranteed at least 0.5 with perfect omission.")

if __name__=='__main__':
    rng=np.random.default_rng(27903)
    for D in range(6):
        for j in range(20):check(D,rng)
    print("120 random rectangular lifts and 12-step words.")
    repeat()
    restricted(rng)
