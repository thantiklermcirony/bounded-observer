"""R585. Compare real-time readouts, spectral residuals and a stability estimate."""
import numpy as np
from math import pi,cosh,exp,sqrt,factorial,tanh,log
from itertools import product

I=np.eye(2)
P=[I,np.array([[0.,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1])]
W=[np.kron(x,y) for x,y in product(P,repeat=2)]
single=W[4::4]+W[1:4]

def near(x,y):
    assert np.max(np.abs(x-y))<2e-11,(x,y)

def real(x):
    near(x.imag,0)
    return x.real

def mean(p,A):
    return np.dot(p,A.diagonal())

def ordered(p,B,A):
    val=0
    for r in [-1,1]:
        T=(np.eye(4)+r*B)/2
        val+=r*mean(p,T@A@T)
    return real(val)

def check(Q,y,v,g):
    p=np.exp(-v)
    p/=p.sum()
    u=y[:,None]-y
    z=v[:,None]-v
    w=(p[:,None]+p)/2
    N=8
    L=2*exp(2*g)
    a,b,h=.0001,9.,.0002
    t=np.arange(0,b,h)+h/2
    mass=h/np.sinh(pi*t)
    # Independent equal-bin midpoint quadrature from zero. Select the
    # integration rule used for the analytic error estimate separately.
    integ=2j*(np.sin(t[:,None]*u.ravel())*mass[:,None]).sum(axis=0).reshape(4,4)
    near(integ,1j*np.tanh(u/2))
    edges=np.linspace(a,b,501)
    mid=(edges[1:]+edges[:-1])/2
    weights=np.diff(np.log(np.tanh(pi*edges/2)))/pi
    pieces=2j*(np.sin(mid[:,None]*u.ravel())*weights[:,None]).sum(axis=0).reshape(4,4)
    delta=max(np.diff(edges))
    budget=4*g*a/pi+2*log(1/tanh(pi*b/2))/pi+2*g*delta*weights.sum()
    Words=[Q.conj().T@B@Q for B in W]
    def residual(A,B,T):
        return real(np.sum(w*B.T*T*A)-.5j*mean(p,B@A-A@B))
    eps=0
    count=0
    for A0 in single:
        A=Q.conj().T@A0@Q
        Bstar=1j*(u-z)*A
        X=real(mean(p,Bstar@Bstar))
        rb=residual(A,Bstar,integ)
        near(rb,np.sum(w*abs(A)**2*(u-z)*(np.tanh(u/2)-np.tanh(z/2))))
        for m in [1,2,3,4]:
            D=2*g*(factorial(m)*L)**(1/m)
            assert rb>=X/(2*cosh(D)**2)-1e-12
        local=0
        for B0,B in zip(W,Words):
            if np.linalg.norm(A0@B0+B0@A0)>1e-8: continue
            r=residual(A,B,integ)
            assert abs(residual(A,B,pieces)-r)<=budget+1e-12
            local=max(local,abs(r))
            comp=0
            for sign in [-1,1]:
                V=(np.eye(4)-1j*sign*B)/sqrt(2)
                comp+=sign*real(mean(p,V.conj().T@A@V))/2
            near(comp,.5j*mean(p,B@A-A@B))
            for t0 in [0,.3,2.4]:
                phase=np.exp(1j*u*t0)
                c=ordered(p,B,A*phase)-ordered(p,A,B*phase)
                near(c,np.sum(w*B.T*2j*np.sin(u*t0)*A))
            count+=1
        assert rb<=sqrt(N)*L*sqrt(max(X,0))*local+1e-12
        eps=max(eps,local)
    gap=max(abs(np.dot(M.diagonal(),y-v))/4 for M in Words[1:])
    assert gap<=sqrt(N)*L**2*cosh(2*g*L)**2*eps+1e-12
    return eps,count

def main():
    rng=np.random.default_rng(585)
    cases=0
    for mode in ['equilibrium','gap mismatch','degenerate clock']:
        largest=0.
        for _ in range(5):
            Q,_=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))
            y=np.array([-.34,-.16,.03,.23])
            if mode=='degenerate clock': y[1]=y[0]
            v=y.copy()
            if mode!='equilibrium':v[1]=.12
            eps,n=check(Q,y,v,.34)
            assert (eps<1e-11 if mode=='equilibrium' else eps>.001)
            largest=max(largest,eps)
            cases+=n
        print(mode,'largest residual',f'{largest:.8f}')
    print('Ordered-pair checks',cases,'timed signed probes',cases*3)
    assert cases==720

if __name__=='__main__':main()
