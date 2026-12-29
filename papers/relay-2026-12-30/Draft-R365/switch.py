"""R365. Finite autonomous approximation of a relay switch. NumPy, Python 3.11+."""
from math import acos, asin, pi, sin, cos, sqrt
import numpy as np

X = np.array([[0.,1.],[1.,0.]])
Y = np.array([[0.,-1j],[1j,0.]])
I = np.eye(2)
B = np.kron(X,Y)
A = np.kron(Y,I)
O = np.kron(I,X)


def vector(H, t, state):
    e,Q=np.linalg.eigh(H)
    return Q@(np.exp(-1j*t*e)*(Q.conj().T@state))


def check(a, b, fraction, sizes):
    w=sqrt(a*a+b*b)
    t0=acos(-(b/a)**2)/w
    t1=t0+acos(b/a)/b
    T=t0+fraction*(t1-t0)
    goal = sin(min(pi/2,asin(b/a)+b*(T-t0)))
    print("Rates %.2f %.2f, T %.5f, intended bias %.8f" % (a,b,T,goal))
    for N in sizes:
        k=np.arange(N+1)
        hop=np.sqrt(k[1:]*(N+1-k[1:]))*pi/(2*T)
        C=np.diag(hop,1)+np.diag(hop,-1)
        def P(t):
            return np.eye(N+1) if t>=T else np.diag((k<N*sin(pi*t/(2*T))**2).astype(float))
        bound=sum(r/min(sin(pi*t/(2*T)),cos(pi*t/(2*T)))
                  for r,t in [(a,t0),(b,t1)] if t<T)*T*sqrt(pi/N)/2
        err=0.
        bias=0.
        for sign in (1,-1):
            H=np.kron(np.eye(4),C)+np.kron(sign*A*a/2,P(t0))+np.kron(B*b/2,P(t1))
            z=np.eye(4)[:,0]
            init=np.kron(z,np.eye(N+1)[:,0])
            target=vector((a*sign*A+b*B)/2,t0,z)
            target=vector(b*B/2,min(T,t1)-t0,target)
            assert abs(sign*np.vdot(target,O@target).real-goal)<3e-12
            target=np.kron(target,(-1j)**N*np.eye(N+1)[:,-1])
            psi=vector(H,T,init)
            err=max(err,np.linalg.norm(psi-target))
            bias+=sign*np.vdot(psi,np.kron(O,np.eye(N+1))@psi).real/2
        assert err<bound+1.e-10 and bias<=goal+1.e-10
        assert goal-bias<=2*err+1.e-10
        print("N %3d, achieved %.7f, vector error %.7f, conservative bound %.7f" %
              (N,bias,err,bound))


if __name__=="__main__":
    for f in (.85,1.,1.25):
        check(2.,1.,f,[8,24,64,128])
