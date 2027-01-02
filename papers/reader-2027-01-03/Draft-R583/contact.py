"""Six local pulses on three copies. Finite work sign from the first spectral line."""
import numpy as np
from math import pi
from fractions import Fraction as Fr
from itertools import product

def kron(*args):
    t=1.
    for a in args:t=np.kron(t,a)
    return t
def additive(H,k):
    d=len(H)
    return sum(kron(np.eye(d**i),H,np.eye(d**(k-i-1))) for i in range(k))

def port():
    # Two-site version of R582, m=2. All system observables act through site 1.
    G=kron(np.array([[0.,0.],[1.,0.]]),np.eye(2))
    P=G@G.T
    v=np.array([0.,-1.,1.,0.])/np.sqrt(2)
    H=2*np.diag([0.,1.,1.,2.])-np.outer(v,v)-np.diag([0.,0.,0.,1.])
    R=np.diag([4.,2.,2.,1.])/9
    joint=additive(H,3)
    rho=kron(R,R,R)
    g=kron(G,P,P)
    assert np.linalg.norm(rho@g-.5*g@rho)<1.e-14
    one,v=np.linalg.eigh(H)
    V=kron(v,v,v)
    e=np.array([sum(x) for x in product(one,repeat=3)])
    assert np.linalg.norm(joint@V - V*e)<1.e-11
    g0=V.T@g@V
    weights=e[:,None]-e[None,:]
    mask=abs(g0)>1e-10
    lines=sorted({round(v) for v in weights[mask]})
    print('Loaded port times two occupation tests, frequencies',lines)
    assert lines==[-1,0,1,2,3,4]
    low=V@(g0*(abs(weights+1)<1e-10))@V.T
    assert np.linalg.norm(joint@low-low@joint+low)<1e-12
    predicted=.5*np.trace(rho@low.T@low)
    pulses=[]
    for j in range(6):
        t=2*pi*j/6
        K=(np.exp(1j*t)*g+np.exp(-1j*t)*g.T)/6
        U=(V*np.exp(-1j*t*e))@V.T
        pulses.append(U.conj().T@K@U)
    assert np.linalg.norm(sum(pulses)-low-low.T)<1.e-12
    print('Predicted W/amplitude^2',Fr(float(predicted)).limit_denominator(1000000))
    for a in [.5,.1,.01,.001]:
        op=np.eye(len(rho))
        for K in pulses:
            # 6*K is a partial involution. No truncation of its exponential.
            m=6*K
            gate=np.eye(len(K)) - 1j*np.sin(a/6)*m + (np.cos(a/6)-1)*(m@m)
            op=gate@op
        assert np.linalg.norm(op.conj().T@op-np.eye(len(op)))<1.e-11
        gain=np.trace(joint@(rho-op@rho@op.conj().T)).real
        # Energy difference also computed by signed transitions to avoid cancellation.
        rot=V.T@op@V
        r=V.T@rho@V
        assert np.linalg.norm(r-np.diag(np.diag(r)))<1.e-10
        stable=-np.sum(weights*abs(rot)**2*np.diag(r)[None,:])
        assert abs(gain-stable)<1.e-12
        print('Amplitude %.3f, W %.11g, W/a^2 %.10f'%(a,stable,stable/a**2))
    assert abs(stable/a**2-predicted)<1.e-7 and stable>0

def star():
    # Three laboratories can disagree even under full local equilibrium.
    configurations=list(product([-1,1],repeat=3))
    states={x:Fr(5+2*x[0]*(x[1]+x[2]),40) for x in configurations}
    assert min(states.values())>0 and sum(states.values())==1
    E=lambda x:-x[0]*(x[1]+x[2])
    for i in range(3):
        field=lambda x:x[1]+x[2] if i==0 else x[0]
        h=2 if i==0 else 1
        prob=lambda sign:sum(w for x,w in states.items() if field(x)==h and x[i]==sign)
        ratio=prob(1)/prob(-1)
        assert ratio==(Fr(9) if i==0 else Fr(7,3))
        print('Site',i,'aligned ratio',ratio,'inverse temperature %.10f'%(np.log(float(ratio))/(2*h)))
    for k in [1,2,3]:
        work=[]
        for tup in product(states,repeat=k):
            amp=Fr(1)
            for x in tup:amp*=states[x]
            work.append((sum(map(E,tup)),amp))
        gain=sum(E*p for E,p in work)-sum(e*p for e,p in zip(sorted(e for e,_ in work),sorted((p for _,p in work),reverse=True)))
        print('Copies',k,'all-control ergotropy',gain)
        assert (gain>0)==(k==3)
    # Rotate A by Ry(pi/2) then read -Y_A at pi/8, before/after flipping B.
    result=[]
    for rev in (1,-1):
        result.append(sum(float(p)*a*np.sin(pi*(rev*b+c)/4) for (a,b,c),p in states.items()))
    assert np.allclose(result,[.4,0])
    print('A reads -Y, without then with B flip: %.1f %.1f'%tuple(abs(x) for x in result))
if __name__=='__main__':
    port()
    star()
