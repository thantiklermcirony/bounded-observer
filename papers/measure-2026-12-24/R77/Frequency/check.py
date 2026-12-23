"""Boundary susceptibility, sharp bounds and exact pairs hiding different signs."""
import numpy as np
from fractions import Fraction as F
from scipy.linalg import block_diag
rng=np.random.default_rng(7703)
def dense(n):
    a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return np.linalg.qr(a)[0]
def test(A,W,D,Z,z,x,lam):
    H=np.block([[A,W.conj().T],[W,D]])
    L=block_diag(z,Z)
    J=(L@H+H@L-1j*lam*(L@H-H@L))/2
    N=len(D)
    def lift(t):
        k=np.linalg.solve(D-t*np.eye(N),-W)
        f=(A+W.conj().T@k).item()
        return np.vstack([np.eye(1),k]),k,f
    up,kp,fp=lift(x)
    um,km,fm=lift(-x)
    def el(x,y):return (x.conj().T@y).item()
    n=(fm-fp)/(2*x)
    assert abs(n-el(km,kp))<2e-10
    np_,nm=el(kp,kp).real,el(km,km).real
    dp=(np_-z*(el(up,J@up)-z*fp)/x)/2
    dm=(nm+z*(el(um,J@um)-z*fm)/x)/2
    u=(el(um,J@up)-z*(fp+fm)/2)/(2j*z*x)
    Pi=(np.eye(N)-z*Z)/2
    assert max(abs(dp-el(kp,Pi@kp)),abs(dm-el(km,Pi@km)),abs(u-lam*el(km,Pi@kp)))<3e-10
    spread=nm+np_-2*n.real
    d=(dp.real+dm.real)/2
    if lam!=0:
        h=u/lam
        assert abs(h)**2<=(dp*dm).real+1e-8
        assert abs(n-h)**2<=((np_-dp)*(nm-dm)).real+1e-8
        assert d-spread/2-1e-9<=h.real<=d+1e-9
    # Read the derivative from the full pair of internal frequency blocks.
    def shifted(q):
        K=np.block([[H+x*np.eye(N+1),q*J],[q*J,H-x*np.eye(N+1)]])
        o=[0,N+1]
        t=[i for i in range(2*N+2) if i not in o]
        W0=K[np.ix_(t,o)]
        return (K[np.ix_(o,o)]-W0.conj().T@np.linalg.solve(K[np.ix_(t,t)],W0))[0,1]
    eps=1e-6
    assert abs((shifted(eps)-shifted(-eps))/(2*eps)-el(um,J@up))<1e-7
    return d,spread/2,u
cnt=0
for n in (1,2,4,8):
    for trial in range(15):
        v=dense(n)
        Q=dense(n)
        Z=(v*rng.choice([-1,1],size=n))@v.conj().T
        D=(Q*(rng.uniform(1.3,2.,n)*rng.choice([-1,1],size=n)))@Q.conj().T
        W=(rng.normal(size=(n,1))+1j*rng.normal(size=(n,1)))/np.sqrt(n)
        for z in (-1,1):
            for lam in (-1.,0.,.6,1.):
                test(np.array([[.27]]),W,D,Z,z,.35,lam)
                cnt+=1
print(cnt,"Hermitian hidden systems. Mixed and static reads, Gram bounds and driven derivative passed.")

for t in (F(1,2),F(1,4),F(1,10),F(1,20),F(1,100)):
    a=1/(1-t*t)**2
    hi=1/(1-2*t*t)
    assert a*hi*(1-2*t*t)==a
    assert a/hi==a-2*t*t*a
    x=float(t)
    d=np.array([[0.,1.,0.],[1.,0.,0.],[0.,0.,2.]])
    w=np.array([[1.],[0.],[0.]])
    v=np.array([0.,np.sqrt(1-x*x),x])
    P=np.diag([1.,0.,0.])+np.outer(v,v)
    actual=test(np.zeros((1,1)),w,d,np.diag([-1.,1.,-1.]),-1,x,1.)
    rival=test(np.zeros((1,1)),w,d,2*P-np.eye(3),-1,x,float(hi))
    assert np.max(abs(np.array(actual)-np.array(rival)))<1e-10
    off=test(np.zeros((1,1)),w,d,2*P-np.eye(3),-1,x/2,float(hi))
    assert abs(off[0]-1/(1-(x/2)**2)**2)>1e-6
    print("Energy",str(t),"sharp gain interval [1, "+str(hi)+"], higher gain matches at both tones and fails at half the energy.")
