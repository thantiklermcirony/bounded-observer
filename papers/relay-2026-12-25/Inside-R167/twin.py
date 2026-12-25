"""Two-register one-bit comparator. Constructed Hamiltonians, no measured data."""
from fractions import Fraction as F
import numpy as np
from rebuild import pair,move,adj,near,cell,I,X,tensor

def parity(d):
    S = np.eye(d*d).reshape(d,d,d,d).transpose(1,0,2,3).reshape(d*d,d*d)
    R = np.eye(d*d)
    return tensor((R+S)/2,I)+tensor((R-S)/2,X)

def direct(U,V,rho,a):
    d=len(rho)
    C=parity(d)
    W=C@tensor(U,V,I)@C
    final=W@tensor(rho,rho,cell((1-a)/2))@adj(W)
    return np.trace(final[1::2,1::2]).real

def general():
    rng=np.random.default_rng(167)
    def state(d):
        A=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        R=A@adj(A)
        return R/np.trace(R)
    for d in (2,3,4,5):
        for _ in range(12):
            A,B,R=[state(d) for _ in range(3)]
            U,V=[move(H,7.) for H in (A,B)]
            a=rng.uniform(.1,1.)
            near(direct(U,np.exp(.7j)*U,R,a),(1-a)/2)
            gap=1-abs(np.trace(R@adj(U)@V))**2
            assert gap>1e-8
            near(direct(U,V,R,a),(1-a)/2+a*gap/2)
            t=.0002
            H=A-B
            var=np.trace(R@H@H).real-np.trace(R@H).real**2
            g=1-abs(np.trace(R@adj(move(A,t))@move(B,t)))**2
            near(g/t**2,var,3e-5)
    near(direct(I,np.diag([1.,-1.]),cell(0.),1.),0.)
    print('48 noncommuting tests and 48 phase controls across dimensions 2 to 5.')
    print('Small-time variance checked. Singular input misses a relative sign.')

def chains():
    q=np.array([1,1,2,3])@((np.arange(16)[None,:]>>np.arange(3,-1,-1)[:,None])%2)
    e1=[8,4]
    e6=[11,7]
    assert set(e1)==set(np.where(q==1)[0]) and set(e6)==set(np.where(q==6)[0])
    g=.3
    singlet=np.array([0,1,-1,0])/np.sqrt(2.)
    C=parity(2)
    for number,K in enumerate(pair()):
        A=K[np.ix_(e1,e1)]
        B=K[np.ix_(e6,e6)]
        G=C@tensor(tensor(A,I)+tensor(I,B),I)@C
        for phase in np.linspace(-4,4,65)*np.pi/8:
            t=phase/g
            full=move(K,t)
            U,V=full[np.ix_(e1,e1)],full[np.ix_(e6,e6)]
            near(adj(U)@U,I)
            near(adj(V)@V,I)
            W=move(G,t)
            near(W,C@tensor(U,V,I)@C)
            x=np.sin(phase)**2
            p=number*(1-(1-x)**3)
            near(1-abs(singlet@tensor(U,V)@singlet)**2,p)
            near(direct(U,V,I/2,1.),p/2)
            near(direct(U,V,I/2,.8),.1+.4*p)
    w=2*F(128,405)*F(4,405)
    from math import comb
    loss=1-F(comb(6,3),2**6)
    near(np.mean([1-np.cos(t)**6 for t in 2*np.pi*np.arange(32)/32]),float(loss))
    trial=w*loss/2
    print('130 joint evolutions. Full 16-state blocks, encoded 8-state generator and singlet agree.')
    print('Phase-uniform alternative. Singlet leakage 11/16, product comparator 11/32.')
    print('Thermal acceptance',w,'unconditional detection',trial)
    for rate in (loss,loss/2,trial):
        N=int(np.ceil(np.log(.01)/np.log1p(-float(rate))))
        assert (1-rate)**N<=F(1,100)<(1-rate)**(N-1)
        print(rate,N,'independent runs for miss probability at most 1 percent.')
    print('PASS. Exact ideal controls, assumed phase law, no experimental observations.')

if __name__=='__main__':
    general()
    chains()
