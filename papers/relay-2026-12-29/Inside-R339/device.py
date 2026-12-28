"""Explicit tensor Hamiltonians for the R339 internal comparison."""
import itertools as it
import math
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply, norm as snorm
from numpy.linalg import norm

def parity(p):
    return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))

def alt(d):
    a=np.zeros([d]*d,complex)
    for p in it.permutations(range(d)):a[p]=parity(p)
    return a.ravel()/np.sqrt(math.factorial(d))
def local(a,i,d,n):
    return sp.kron(sp.eye(d**i),sp.kron(a,sp.eye(d**(n-1-i)),format='csr'),format='csr')
def compare(A,t,redundant=False,bad=False):
    d=len(A)
    reps=1+int(redundant)
    n=2*reps
    ops=[local(A,i,d,d) for i in range(d)]
    S=sum(ops)
    minus=ops[0]-ops[1]
    plus=ops[0]+ops[1]-2*S/d
    X=np.array([[0,1],[1,0]])
    B=sp.kron(S,sp.eye(2**n),format='csr')
    T=(5 if redundant else 3)*B
    for i,operator in enumerate((minus,plus)):
        for j in range(reps):
            T=T+np.sqrt(j+1)*sp.kron(operator,local(X,i*reps+j,2,n),format='csr')
    assert snorm(B@T-T@B)<1.e-9
    a=alt(d)
    assert norm(S@a-A.trace()*a)<1.e-10
    if bad:
        # All slots prepared in the same superposition, with no alternating projection.
        a=np.ones(d**d)/np.sqrt(d**d)
    v=np.kron(a,np.eye(2**n)[0])
    w=expm_multiply((-1j*t)*T,v)
    p=(abs(w.reshape(-1,2**reps,2**reps))**2).sum(axis=0)
    assert abs(p.sum()-1)<1.e-10
    return p[1:,1:].sum(),p[1:,:].sum()
def branch(E,t,redundant=False):
    x=np.array(E)-np.mean(E)
    n=len(x)
    def f(z):
        if redundant:return 1-np.cos(z)**2*np.cos(z*np.sqrt(2))**2
        return np.sin(z)**2
    m=f(t*(x[:,None]-x))
    p=f(t*(x[:,None]+x))
    return np.array([(m*p).sum(),m.sum()])/(n*(n-1))
rng=np.random.default_rng(339)
def basis(E):
    d=len(E)
    U=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
    assert norm(np.linalg.multi_dot([U,np.diag(E),U.conj().T])- (U*E)@U.conj().T)<1.e-12
    y=alt(d).reshape([d]*d)
    for i in range(d):y=np.moveaxis(np.tensordot(U,y,axes=(1,i)),0,i)
    assert norm(y.ravel()-np.linalg.det(U)*alt(d))<1.e-11
    return (U*E)@U.conj().T
if __name__=='__main__':
    print('Spectrum          time      simple        redundant')
    for label,E,t in [('balanced',[-1,-1,1,1],.35),('split',[-1,-.5,.5,1],.35),
                      ('alias',[-3,-1,1,3],np.pi/2),('unbalanced',[-1,-1,-1,1],.37)]:
        H=basis(E)
        vals=[]
        for red in [False,True]:
            out=compare(H,t,red)
            assert norm(out-branch(E,t,red))<1.e-11
            vals.append(out[0])
        print('%-15s %7.4f   %.10f   %.10f'%(label,t,*vals))
    for d in (2,3,4):
        for j in range(5):
            E=rng.uniform(-1,1,d)+.57
            t=rng.uniform(.18,1.3)
            det=compare(basis(E),t)
            assert norm(det-branch(E,t))<1.e-10
    print('23 full tensor evolutions. Determinant, bare-energy and event tests passed.')
    for j in range(1500):
        a,b=rng.uniform(.05,1,2)
        t=rng.uniform(.08,.38)
        E=np.array([-a,-b,a,b])
        hit,marg=branch(E,t)
        p,r=[abs(np.exp(1j*E*s).mean())**2 for s in (2*t,4*t)]
        assert abs(1-1.5*marg-p)<1e-12
        assert abs(np.sqrt(r)-2*p+1-3*hit)<1e-12
        F=np.cos(t*(a-b))**2
        assert abs(hit-2*np.sin(t*(a+b))**2*(1-F)/3)<1.e-12
        d=rng.integers(2,14)
        E=rng.uniform(-1,1,d)
        x=E-E.mean()
        delta=2*t*max(abs(x))
        hi=2*d/(d-1)*t**4*np.var(x*x)
        hit=branch(E,t)[0]
        assert hi*np.sinc(delta/np.pi)**4-1.e-12<=hit<=hi+1.e-12
    print('1500 four-mode inversions and 1500 arbitrary centered variance bounds passed.')
    x=compare(np.diag([-1,-1,1,1]),.35,bad=True)[0]
    assert .01<x<.1
    print('Balanced levels, unfiltered product. False double event %.9f.'%x)
    p=branch([-1,-.5,.5,1],.35)[0]
    print('Half-speed example. %d independent trials for 99 percent chance of a click.'%
          math.ceil(math.log(.01)/math.log1p(-p)))
