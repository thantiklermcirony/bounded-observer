"""Direct patch-energy check in lifted positive networks, no experiments."""
from itertools import product
import numpy as np

rng=np.random.default_rng(465)
S=np.array(list(product([0,1],repeat=3)),int)
def close(a,b):
    assert np.max(np.abs(a-b))<1.e-10

def energy(n,d,links,theta):
    X=np.array(list(product(range(n),repeat=3)))
    fx=np.all(X<2,axis=1)/np.sqrt(8)
    total=0.
    for s,z,A in links:
        Y=X+s+n*z
        rho=np.exp(1j*((Y//n)@theta))
        fy=np.all(Y%n<2,axis=1)/np.sqrt(8)*rho
        for e in np.eye(d):
            diff=(fx-fy)[:,None]*e
            total+=np.trace(diff.conj().T@diff@A).real/d
    return total

def check(n,d):
    links=[]
    for s in S:
        for _ in range(3):
            z=rng.integers(-4,5,size=3)
            B=rng.normal(size=(d,d))
            A=B.T@B/100.
            links.append((s,z,A))
    theta=rng.uniform(-np.pi,np.pi,size=3)
    z0=np.zeros(3)
    D=energy(n,d,links,theta)-energy(n,d,links,z0)
    t=np.array([np.trace(A) for s,z,A in links])
    m=np.array([np.prod(2-s) for s,z,A in links])
    Z=np.array([z for s,z,A in links])
    norm2=(Z**2).sum(axis=1)
    close(D,np.sum(m*t*(1-np.cos(Z@theta)))/(4*d))
    assert D>0
    T=t[norm2>0].sum()
    J=(norm2*t).sum()
    B=(norm2**2*t).sum()
    assert J<=np.sqrt(T*B)+1.e-10
    assert J<=(norm2*m*t).sum()+1.e-10
    assert T<=(m*t)[norm2>0].sum()+1.e-10
    p=rng.normal(size=3)
    gap=sum((((s+n*z)@p)**2-(s@p)**2)*A for s,z,A in links)
    assert np.linalg.norm(gap,2)<=(n*n+2*np.sqrt(3)*n)*(p@p)*J+1.e-9
    short=[(s,z0.astype(int),A) for s,_,A in links]
    close(energy(n,d,short,theta),energy(n,d,links,z0))
    return D

def run():
    v=[check(n,d) for n in (4,5,7) for d in (1,2,4) for _ in range(8)]
    print("direct energy, collapsed lifts and moment bounds",len(v))
    n,d=4,2
    e=np.array([1,0,0])
    print("winding   contrast maximum    acoustic shift")
    for q in (1,10,100,1000):
        A=np.diag([1.,0.])/(n*q)**2
        link=[(S[0],q*e,A)]
        D=energy(n,d,link,np.pi/q*e)
        close(D,4/(d*(n*q)**2))
        close(A[0,0]*(n*q)**2,1.)
        print(f"{q:7d}   {D:16.11f}    1")
    for den in (2,3,5,7):
        close(energy(n,d,[(S[0],210*e,np.eye(d))],2*np.pi/den*e),0.)
    print("common multiple defeated all four rational settings")

if __name__=="__main__":
    run()
