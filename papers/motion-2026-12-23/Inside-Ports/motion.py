"""Examples for the three-stop law and omitted reset. All frequencies in turns."""
import numpy as np
from math import sqrt, pi
from itertools import combinations,product
from parity import phase,T

def false_two():
    # At 1 and sqrt(2)/4 use log ratio vector (1,sqrt(2)/4).
    r,s=T[1:]
    x=np.array([0.,1.,r])
    p=np.exp(x);p/=sum(p)
    f=.2*x+np.array([0.,0.,1.])
    for time,rate in [(1,.2),(r,.2*r+1)]:
        assert np.allclose(phase(time,f),phase(rate,x))
    assert abs(np.dot(f[1:],[r,-1]))>.99
    print('Two-stop rival probabilities',' '.join('%.9f'%z for z in p))
    print('Rival matches at 1 and sqrt(2)/4. Wedge magnitude 1.')
    # Check a finite illustration, not a proof against arbitrary windings.
    print('Best phase residual at third stop, winding up to 500 each way %.9g'%
        min(abs((s-k*r+.5)%1-.5) for k in range(-500,501)))

def drifting():
    ts=(0.,*T)
    gaps=[1/(2*abs(u-v)) for u,v in combinations(ts,2)]
    vals=np.array([np.dot(gaps,v) for v in product([0.,1.],repeat=len(gaps))])
    C=lambda t:phase(t,vals)/sqrt(len(vals))
    c=np.array([C(t) for t in ts])
    assert np.linalg.norm(c@c.conj().T-np.eye(4))<1e-11
    # Omega on three levels. At the stops use deliberately incompatible labels.
    x=np.array([0.,1.,.5])
    labels=[0.,.25,.25,.25]
    W=np.eye(192,dtype=complex)
    for state,rate in zip(c,labels):
        W+=np.kron(np.outer(state,state.conj()),np.diag(phase(rate,x)-1))
    assert np.linalg.norm(W.conj().T@W-np.eye(len(W)))<1e-11
    V=np.kron(c[0][:,None],np.eye(3))
    def out(t):
        return W@(np.repeat(phase(t,vals),3)[:,None]*(W.conj().T@V))
    for t,state,r in zip(ts,c,labels):
        assert np.linalg.norm(out(t)-np.kron(state[:,None],np.diag(phase(r,x))))<1e-11
    p=np.exp(x);p/=p.sum()
    def purity(t):
        v=np.einsum('abc,c->abc',out(t).reshape(64,3,3),np.sqrt(p)).reshape(64,9)
        return np.linalg.norm(v.conj().T@v)**2
    assert all(abs(purity(t)-1)<1e-12 for t in ts)
    mid=T[1]/2
    assert purity(mid)<.99999
    print('Static clock dimension 64. All three record outputs exact to 1e-11, helper orthogonal to start.')
    print('Purity at sqrt(2)/8 is %.9f.'%purity(mid))
    print('Clock width %.9f. A candidate on the shared curve is pure.'%sum(gaps))

def faithful():
    # A noncommuting interaction within one side, a mixed helper and a fixed reference.
    X=np.array([[0.,1.],[1.,0.]]);Z=np.diag([1.,-1.]);I=np.eye(2)
    D=.35*np.kron(Z,Z)+.44*np.kron(X,I)+.2*np.kron(I,X)
    h,V=np.linalg.eigh(D)
    p=np.exp(h);p/=sum(p)
    omega=((V*np.sqrt(p))@V.T).reshape(-1)
    eta=np.diag([.73,.27])
    state=np.kron(np.outer(omega,omega),eta)
    K=np.kron(np.kron(.31*D,np.eye(4)),I)+np.kron(np.eye(16),.42*Z)
    w,Q=np.linalg.eigh(K)
    for t in [*T,*np.arange(41)/40]:
        U=(Q*phase(t,w))@Q.conj().T
        direct=U@state@U.conj().T
        candidate=((V*(np.sqrt(p)*phase(.31*t,np.log(p))))@V.T).reshape(-1)
        assert np.linalg.norm(direct-np.kron(np.outer(candidate,candidate.conj()),eta))<1e-11
    print('Interacting two-qubit side, mixed helper. System and helper verified at 44 time entries.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    false_two()
    drifting()
    faithful()
