"""Independent Fock-space checks of Receiver.md, plus a trajectory replay."""
import numpy as np
from itertools import combinations


def lift(u):
    n=len(u)
    F=np.zeros((2**n,2**n),dtype=complex)
    F[0,0]=1
    for r in range(1,n+1):
        orders=list(combinations(range(n),r))
        labels=[sum(1<<(n-i-1) for i in s) for s in orders]
        for i,m in zip(orders,labels):
            for j,k in zip(orders,labels):
                F[m,k]=np.linalg.det(u[np.ix_(i,j)])
    assert np.linalg.norm(F@F.conj().T-np.eye(len(F)))<2.e-13
    return F


def reduce(x,d):
    return np.trace(x.reshape(d,len(x)//d,d,len(x)//d),axis1=1,axis2=3)


def random_matrix(gen,n):
    return gen.normal(size=(n,n))+1j*gen.normal(size=(n,n))


def trial(gen,n,k):
    u=np.linalg.qr(random_matrix(gen,n))[0]
    eta=np.linalg.norm(u[:k,0])**2
    r=2**(n-1)
    b=random_matrix(gen,r)
    parity=np.array([i.bit_count()%2 for i in range(r)])
    b[parity[:,None]!=parity[None,:]]=0
    b=b@b.conj().T
    b/=np.trace(b)
    F=lift(u)
    R=np.linalg.qr(u[:k,:1],mode="complete")[0].conj().T
    R[0]=u[:k,0].conj()/np.sqrt(eta)
    M=lift(R)
    P=[np.array([[0.,1],[1,0]]),np.array([[0.,-1j],[1j,0]]),np.diag([1.,-1])]
    gains=[]
    for j,A in enumerate(P):
        y=reduce(F@np.kron(A,b)@F.conj().T,2**k)
        upper=np.sum(abs(np.linalg.eigvalsh(y)))/2
        z=reduce(M@y@M.conj().T,2)
        predicted=eta if j==2 else np.sqrt(eta)
        assert abs(upper-predicted)<1.e-12
        assert np.linalg.norm(z-predicted*A)<1.e-12
        gains.append(upper)
    ref=np.array([1.,0.,0.,1.])/np.sqrt(2)
    pair=np.outer(ref,ref)
    d=np.kron(np.eye(2),F)
    out=reduce(d@np.kron(pair,b)@d.conj().T,2**(k+1))
    m=np.kron(np.eye(2),M)
    test=reduce(m@out@m.conj().T,4)
    assert abs(ref@test@ref-(1+sum(gains))/4)<2.e-12


def stream():
    N=32
    angles=np.arange(N)*2*np.pi/N
    modes=np.exp(1j*np.outer(np.arange(N),angles))/np.sqrt(N)
    tau=.5131
    p=np.pi/8
    phase=2*tau*np.sin(p)-p
    shift=(np.arcsin(np.sqrt(.9))-np.arcsin((1+1/np.sqrt(3))/2))/phase
    print("slip %.12g, angular bound %.4f ticks"%(phase,shift))
    for v,gap,t in [(-1,1,16),(0,1,16),(1,1,16),(1,8795,48)]:
        U=(modes*np.exp(1j*gap*(v*angles-2*tau*np.sin(angles))))@modes.conj().T
        x=modes.copy()
        rows=[]
        for j in range(t):
            x=U@x
            rows.append(x[0].copy())
            x[0]=0
        Y=np.stack(rows)
        assert np.linalg.norm(Y.conj().T@Y+x.conj().T@x-np.eye(N))<1.e-11
        eta=np.linalg.norm(Y[:,2])**2
        w=Y[:,2]/np.sqrt(eta)
        y=w.conj()@Y
        c=np.linalg.norm(y[np.sin(angles)<-1.e-10])**2
        assert abs(abs(y[2])**2-eta)<1.e-13 and c+eta<1+1.e-12
        print("step %2d spacing %4d visits %2d sea %.7f target+sea %.7f Bell %.7f"%
              (v,gap,t,c,c+eta,(1+np.sqrt(eta))**2/4))


if __name__=='__main__':
    gen=np.random.default_rng(3081)
    count=0
    for n in (3,4,5):
        for k in range(1,n):
            for _ in range(6):
                trial(gen,n,k)
                count+=1
    print(count,"Fock matrices with parity-even correlated backgrounds passed.")
    stream()
