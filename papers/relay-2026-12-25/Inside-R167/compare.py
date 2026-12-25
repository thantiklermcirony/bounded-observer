"""Two neighbouring histories with the same stationary state. No external clock reading."""
import numpy as np
from fractions import Fraction as F
from math import sin, pi, sqrt, exp
from rebuild import pair,I,X,N,near,move,adj,tensor,cell

def run():
    g=.3
    basis=np.arange(16)
    charge = np.array([1,1,2,3])@((basis[None,:]>>np.arange(3,-1,-1)[:,None])%2)
    P=np.diag((basis//8).astype(float))
    C=tensor(P,X)+tensor(np.eye(16)-P,I)
    Q=tensor(np.diag(charge),I)
    near(C@C,np.eye(32))
    near(C@Q,Q@C)
    mask = charge.repeat(2)
    p=np.array([2.**(-z) for z in charge])
    omega=np.diag(p/p.sum())
    near([p[charge==j].sum()/p.sum() for j in [1,6]],[128/405,4/405])
    rng=np.random.default_rng(167)
    v=rng.normal(size=16)+1j*rng.normal(size=16)
    inputs=[omega,np.eye(16)/16,np.outer(v,v.conj())/np.vdot(v,v)]
    for number,H in enumerate(pair()):
        K = C@tensor(H,I)@C
        near(K@Q,Q@K)
        for sign in [1,-1]:
            for x,y in [(4,8),(7,11)]:
                near(H[x,y],g)
                near((H[x,x]-H[y,y])**2,12*g*g if number and x==4 else 0)
            for t in [0,.7,pi/(2*g),*rng.uniform(.01,80.,7)]:
                W=move(sign*K,t)
                near(W,C@tensor(move(sign*H,t),I)@C)
                z=sin(g*t)**2
                for state in inputs:
                    if sign==-1:state=state.conj()
                    for a in [0.,.8,1.]:
                        out=W@tensor(state,cell((1-a)/2))@adj(W)
                        diag=np.diag(out).real
                        for j in [1,6]:
                            mass=diag[mask==j].sum()
                            near(mass,np.trace(state[np.ix_(charge==j,charge==j)]))
                            r=diag[(mask==j)&(np.arange(32)%2==1)].sum()/mass
                            s=z*(1-z) if j==1 and number else z
                            near(r,(1-a)/2+a*s)
    print("Two 32-dimensional time-independent generators. 720 conditional meter scores agree.")
    print("Two energy directions, ten times each, three inputs, three meter biases, two sectors.")
    print("Sector probabilities at equilibrium",F(128,405),F(4,405))
    a=F(4,5)
    z=[F(0),F(1,2),F(1)]
    c=sum(z)/3
    d=sum(t*(1-t) for t in z)/3
    base=(1-a)/2
    assert base+a*c==F(1,2) and base+a*d==F(1,6)
    print("Random times. Aligned meter frequencies",base+a*c,base+a*c)
    print("Random times. Detuned meter frequencies",base+a*d,base+a*c)
    for _ in range(120):
        z=np.sin(rng.uniform(-50,50,size=97))**2
        c=z.mean()
        d=(z*(1-z)).mean()
        near(c-d,c*c+z.var())
        assert -1e-12<=d<=c*(1-c)+1e-12
    assert exp(-461*.1**2)<.01
    print("120 distributions. A 0.2 separation costs 461 independent accepted scores per sector")
    print("for either wrong selection probability below 1 percent with the specified threshold.")
    print("PASS. Synthetic finite models.")
if __name__=="__main__":run()
