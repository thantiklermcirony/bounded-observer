"""R465. Verify the cap using full twisted vertex operators."""
import numpy as np
from math import comb,pi
from patch import S,energy,close

rng=np.random.default_rng(4652)

def coeffs(cap):
    c=np.zeros(cap+1)
    b=0.
    for j in range(1,cap+1):
        term=2.*4**j/(j*j*comb(2*j,j))
        b+=term
        for k in range(2*j+1):
            l=abs(k-j)
            c[l]+=term*comb(2*j,k)/4**j*(-1)**l
    assert b<=pi**2
    close(abs(c).sum(),b)
    return c

def returns(links,theta):
    n,d=4,2
    X=np.array(list(np.ndindex((n,n,n))))
    I=np.eye(len(X))
    L=np.zeros((len(X)*d,)*2,dtype=complex)
    for s,z,A in links:
        Y=X+s+n*z
        phases=np.exp(1j*(Y//n@theta))
        R=I-phases[:,None]*I[np.ravel_multi_index((Y%n).T,(n,n,n))]
        L+=np.kron(R.conj().T@R,A)
    lam,U=np.linalg.eigh(L)
    profile=np.all(X<2,axis=1)/np.sqrt(8)
    weights=np.linalg.norm(U.conj().T@np.kron(profile[:,None],np.eye(d)),axis=1)**2/d
    assert -1.e-10<=lam.min() and lam.max()<=2.
    close(weights.sum(),1.)
    close(lam@weights,energy(n,d,links,theta))
    a=weights@np.cos(np.outer(np.sqrt(np.maximum(0,lam)),np.arange(41)))
    return lam@weights,a

def run():
    caps=[1,2,4,8,16,32,40]
    q=np.sin(np.sqrt(2)/2)**2
    c={J:coeffs(J) for J in caps}
    err={J:0. for J in caps}
    for _ in range(32):
        links=[]
        for s in S:
            z=rng.integers(-5,6,size=3)
            W=rng.normal(size=(2,2))
            A=W.T@W
            A/=(2*len(S)*np.linalg.norm(A,2))
            links.append((s,z,A))
        true,out=returns(links,rng.uniform(-pi,pi,3))
        ref,a0=returns(links,np.zeros(3))
        assert true>ref
        for J in caps:
            r=true-out[:J+1]@c[J]
            t=ref-a0[:J+1]@c[J]
            assert min(r,t)>=-1.e-12
            assert max(r,t)<=pi**2*q**(J+1)+1.e-12
            err[J]=max(err[J],abs(r-t))
    print("32 lifted models, 128-dimensional twisted vertex operator")
    print("cap    max contrast bias      bound")
    for J in caps:
        print("%3d    %17.8e   %15.8e"%(J,err[J],pi**2*q**(J+1)))
    print("smallest estimates are at floating point resolution")
if __name__=="__main__":
    run()
