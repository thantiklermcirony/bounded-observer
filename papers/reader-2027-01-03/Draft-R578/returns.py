"""Compare explicit successful filter branches with the algebraic clock witness."""
import numpy as np
from numpy.linalg import norm,eigh
rng=np.random.default_rng(240578)
def herm(n):
    V=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return (V+V.conj().T)/2
def prepare(n):
    return np.eye(n)/np.sqrt(n)
def apply(T,X):
    n=len(X)
    y,U=eigh(T)
    Q=(U*np.sqrt(np.maximum(0,1-y*y)))@U.conj().T
    D=np.block([[T,Q],[Q,-T]])
    assert norm(D@D-np.eye(2*n))<1e-11
    return (D@np.vstack([X,np.zeros_like(X)]))[:n]
def test(B,M,budget=None):
    n=len(B)
    b=norm(B,2) if budget is None else budget
    assert 0<norm(B,2)<=b+1e-14 and b<1
    alpha=norm(M,2)
    s=M/alpha
    u=apply(s,prepare(n)).ravel()
    proj=lambda T:T-M*(np.vdot(M,T)/np.vdot(M,M))
    p=[]
    for sign in [1,-1]:
        y=(np.eye(n)+sign*B)/(1+b)
        v=apply(y,apply(s,apply(y,prepare(n)))).ravel()
        p.append(norm(np.outer(u,v)-np.outer(v,u))**2/4)
    m=np.mean(p)
    a=norm(M)**2/(2*n**2*alpha**4*(1+b)**4)
    ref=a*(norm(proj(B@M+M@B))**2+norm(proj(B@M@B))**2)
    assert abs(ref-m)<1e-12 and max(p)<.5000001
    if min(abs(eigh(M)[0]))>1e-8:
        inv=np.linalg.inv(M)
        e=np.sqrt(2*m)*(1+b)**2*alpha**2*norm(inv,2)*np.sqrt(n)/norm(M)
        C=M@B@inv
        assert norm(B+C)/np.sqrt(n)<=e+1e-10
        assert norm(B@B-np.eye(n)*np.trace(B@B)/n)/np.sqrt(n)<=(1+b)*e+1e-10
    # Independent direct filters for the two homogeneous residuals
    t=B/b
    w=apply(t,apply(s,apply(t,prepare(n)))).ravel()
    z=((apply(t,apply(s,prepare(n)))+apply(s,apply(t,prepare(n))))/2).ravel()
    pw=norm(np.outer(u,w)-np.outer(w,u))**2/4
    pz=norm(np.outer(u,z)-np.outer(z,u))**2/4
    assert abs((4*b*b*pz+b**4*pw)/(1+b)**4-m)<1e-12
    return np.array(p),pz,pw
for n in [2,3,4,5,6]:
    for i in range(100):
        H=herm(n)
        H-=np.trace(H)*np.eye(n)/n
        test(rng.uniform(.03,.94)*H/norm(H,2),herm(n))
print("500 independent Hermitian pairs, dilation, SWAP probabilities and error bounds checked")
Z=np.diag([1.,-1.])
X=np.array([[0.,1.],[1.,0.]])
M=np.kron(np.diag([.5,1.]),X)
B=np.kron(np.eye(2),Z)*.4
assert max(test(B,M,.6)[0])<1e-26
print("Two distinct nonzero masses, same speed: zero")
for f in [1.02,1.2,1.5]:
    probs,pz,pw=test(np.kron(np.diag([1.,f]),Z)*.4,M,.6)
    assert pz<1e-20
    p=probs.mean()
    N=int(np.ceil(np.log(.01)/np.log1p(-p)))
    assert (1-p)**N<=.01<(1-p)**(N-1)
    print("Direct square: probability %.10f, trials for 99%% catch %d"%(pw,int(np.ceil(np.log(.01)/np.log1p(-pw)))))
    print("Relative kinetic factor %.2f, per trial %.10f, trials for 99%% catch %d"%(f,p,N))
y=np.array([1.5,1/1.5,1.8,1/1.8])
p=test(np.diag(y/y.mean()-1),np.kron(np.eye(2),X))[0]
assert p[0]<1e-26 and p[1]>.0001
print("One tilt evades detection, reverse probability %.8f"%p[1])
assert max(test(np.kron(np.diag([.4,.8]),Z),np.kron(np.diag([0.,1.]),X))[0])<1e-26
print("Completely disconnected zero-mass sector remains invisible")
