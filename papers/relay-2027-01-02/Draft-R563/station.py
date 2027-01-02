"""Finite, reversible position readout. NumPy only. Row-major matrix vectors."""
import os
for var in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[var]="1"
import numpy as np
from itertools import combinations,product
kron=np.kron
def dag(x):return x.conj().T
def sq(x):return np.vdot(x,x).real
def close(a,b,tol=4e-11):
    assert np.max(abs(a-b))<tol,(np.max(abs(a-b)),tol)
def apparatus(q):
    d=q**4
    F=np.zeros((q*q,d))
    for a,b,c,g in product(range(q),repeat=4):
        j=((a*q+b)*q+c)*q+g
        F[a*q+g,j]+=int(b==c)
        F[c*q+b,j]-=int(g==a)
    omega=np.eye(q).ravel()/np.sqrt(q)
    close(F@F.T,2*q*(np.eye(q*q)-np.outer(omega,omega)))
    e=kron(omega,omega)
    Q=np.outer(e,e)
    P=F.T@F/(2*q)
    J=np.eye(d).reshape(q*q,q*q,d).transpose(1,0,2).reshape(d,d)
    close(P@P,P)
    close(P@Q,np.zeros_like(Q))
    close(np.trace(P),q*q-1)
    return Q,P,J
def pulse(M,H):return M@H@dag(M)
def action(a,b,c):
    return len(a)-np.trace(a@dag(b)@c@dag(a)@b@dag(c)).real
def direct(doors,m=1,k=7,allow=True,rate=None):
    # Position s, root, other site, bank. Each enabled pulse has rate p.
    q=len(doors[0])
    p=rate if rate is not None else .5/(len(doors)+3)
    assert 0<p and p*(len(doors)+3)<=.5+1e-12
    d=q**4
    Q,P,J=apparatus(q)
    I=np.eye(d)
    V=[kron(U,np.eye(q**3)) for U in doors]
    R=np.zeros((d,d),complex)
    A=R.copy()
    s,w=1.,0.
    hist=[w]
    for step in range(k):
        ds=np.vdot(Q,R).real-s/d
        dw=np.vdot(P,R).real-(q*q-1)*w/(m*d)
        dr=pulse(I-Q,R)+Q*(s/d)-R+pulse(I-P,R)+P*(w/(m*d))-R
        if allow:dr+=pulse(J,R)-R
        da=np.zeros_like(A)
        for U in V: # U sends the other site to the root
            dr+=pulse(U,A)-R
            da+=pulse(dag(U),R)-A
        R+=p*dr
        A+=p*da
        s+=p*ds
        w+=p*dw
        close(s+w+np.trace(R+A),1.)
        hist.append(w)
    return np.array(hist)
def spectral(doors,m):
    # Hilbert-Schmidt coordinates s/sqrt(d), vec(root), vec(other), w/sqrt(md)
    q=len(doors[0])
    d=q**4
    Q,P,J=apparatus(q)
    I=np.eye(d)
    Y=np.eye(d*d)
    def ad(U):return kron(U,U.conj())
    E=np.zeros((2*d*d+2,)*2,complex)
    R=slice(1,d*d+1)
    A=slice(d*d+1,-1)
    E[R,R]+=Y-ad(J)
    for j,B,dim in [(0,Q,d),(-1,P,m*d)]:
        E[R,R]+=Y-ad(I-B)
        E[j,j]+=np.trace(B)/dim
        E[j,R]=-B.ravel().conj()/np.sqrt(dim)
        E[R,j]=-B.ravel()/np.sqrt(dim)
    for u in doors:
        G=ad(kron(u,np.eye(q**3)))
        E[R,A]-=G
        E[A,R]-=dag(G)
        E[R,R]+=Y
        E[A,A]+=Y
    p=.5/(len(doors)+3)
    E*=p
    close(E,dag(E))
    field=np.r_[np.sqrt(d),I.ravel(),I.ravel(),np.sqrt(m*d)]
    close(E@field,np.zeros(len(E)))
    a,V=np.linalg.eigh(E)
    assert a[0]>-1e-12 and a[-1]<1+1e-12
    weights=V[-1,:]*V[0,:].conj()*np.sqrt(m)
    mask=a<1e-11
    lam=np.maximum(0.,1-a)
    lam[mask]=1.
    def prob(t):return (weights@(lam**t)).real
    return prob,mask.sum(),a[~mask].min(),weights[mask].sum().real
def unitary(H,x):
    a,R=np.linalg.eigh(H)
    return (R*np.exp(1j*x*a))@dag(R)
def main():
    X=np.array([[0,1],[1,0.]])
    Z=np.diag([1.,-1.])
    I=np.eye(2)
    print("I,X,Z   w vs time by independent reversible matrix powers")
    print("m    step=7          100       1000      10000      limit      gap")
    for m in (1,27,57):
        doors=[I,X,Z]
        h=direct(doors,m,100)
        close(h[:7],0.)
        close(h[7]*12**7,24*4/(16*8),1e-9)
        f,n,gap,lim=spectral(doors,m)
        assert n==1
        close(np.array([f(i) for i in range(101)]),h)
        close(lim,m/(m+3))
        for i in [0,1,7,21,50,100,500,1000,10000]:
            assert -1e-10<=f(i)<=m/(m+1)+1e-10
            assert abs(f(i)-lim)<=np.sqrt(m)*(1-gap)**i+1e-10
        print(f"{m:2d}   {h[7]:.9e}  {f(100):.6f}  {f(1000):.6f}  {f(10000):.6f}  {lim:.6f}   {gap:.7f}")
    for doors in ([I,X,X],[I,Z,I],[I,unitary(X,.25),unitary(X,.8)]):
        close(direct(doors,k=140),0.)
        f,n,gap,lim=spectral(doors,3)
        assert n>=2
        close(lim,0.)
    close(direct([I,X,Z],k=140,allow=False),0.)
    print("PASS commuting controls and disabled pair exchange")
    print("Five qubit doors, deterministic weak rotations with fixed rescaled generators")
    print("eps    gap/eps^2  w(1/eps^2) w(100/eps^2) w(10000/eps^2)")
    for eps in (1/2,1/4,1/8,1/16,1/32,1/64):
        doors=[I]+[unitary(H,eps) for H in (X,Z,-X,-Z)]
        f,n,gap,lim=spectral(doors,27)
        assert n==1
        close(lim,.9,2e-7)
        close(f(7),direct(doors,27)[7])
        values=[f(round(t/eps**2)) for t in [1,100,10000]]
        print(f"{eps:.6f} {gap/eps**2:.7f}",*(f"{t:.7f}" for t in values))
    print("PASS. Qubit examples test the device. The equilibrium scaling theorem starts at q=3.")
if __name__=="__main__":main()
