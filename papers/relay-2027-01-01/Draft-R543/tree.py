"""Trace overlap, finite-reader trees and controls. No experimental inputs."""
from itertools import product
from math import sqrt
import numpy as np
rng=np.random.default_rng(543)
def close(x,y,tol=3.e-10):
    assert np.max(abs(np.asarray(x)-np.asarray(y)))<tol
def pure(v):return np.outer(v,v.conj())
def random(a,b):return rng.normal(size=(a,b))+1j*rng.normal(size=(a,b))
def orth(n):return np.linalg.qr(random(n,n))[0]
def tr(a):
    z=np.trace(a)
    assert abs(z.imag)<1.e-9
    return float(z.real)
def check(rho,F,M,expect=None):
    N=len(rho)
    I=np.eye(len(rho[0]))
    K=I
    for A in F:K=A@K
    B=tr(K.conj().T@K)
    close(sum(M),I)
    if expect is not None:close(B,expect)
    p=sum(tr(r@r) for r in rho)/N
    E=sum(tr((I-A)@r) for m,r in zip(M,rho) for A in [*F,m])/N
    x=sum(np.trace(m@K@r).real for m,r in zip(M,rho))/N
    assert x>=(1-E)/(1+E)-1.e-9
    assert x*x<=p*B/N+1.e-9
    assert B*p>=N*(max(0,1-E)/(1+E))**2-1.e-9
    return E,B,p

def pair(n,d,a,b,bases):
    X=np.zeros((d**n,d**n),complex)
    for i in range(d):
        A=np.array([[1.]])
        for j in range(n):
            A=np.kron(A,pure(bases[j][:,i]) if j in (a,b) else np.eye(d))
        X+=A
    return X

def trees():
    for n,d in [(3,2),(3,3),(4,2),(5,2),(4,3)]:
        m=d**n
        states=np.eye(m)[:,[j*(m-1)//(d-1) for j in range(d)]]@np.exp(
            2j*np.pi*np.outer(np.arange(d),np.arange(d))/d)/sqrt(d)
        Q=[pure(x) for x in states.T]
        M=[q+(np.eye(m)-sum(Q))/d for q in Q]
        for run in range(12):
            F=[]
            for child in range(1,n):
                bases=[np.eye(d) for _ in range(n)]
                if run>=2:
                    for r in range(n):
                        unit=orth(d)
                        bases[r]=np.linalg.qr(np.eye(d)+(.04 if run<7 else 2)*unit)[0]
                F.append(pair(n,d,rng.integers(child),child,bases))
            rho=[q if run==0 else .97*q+.03*np.eye(m)/m for q in Q]
            E,B,p=check(rho,F,M,d)
            if run==0:close([E,B,p],[0,d,1])
    print('60 trees including different tests at the same parent. Chain budget equals root dimension.')
    # Add an invisible mixed degree of freedom. Score stays perfect but budget doubles.
    twice=lambda x:np.kron(x,np.eye(2))
    F=[pair(3,3,0,i,[np.eye(3)]*3) for i in (1,2)]
    Q=[pure(np.eye(27)[13*i]) for i in range(3)]
    M=[q+(np.eye(27)-sum(Q))/3 for q in Q]
    E,B,p=check([twice(q)/2 for q in Q],list(map(twice,F)),list(map(twice,M)))
    close([E,B,p],[0,6,.5])
    print('Invisible two-state factor: zero error, budget 6 for three labels, mean purity 1/2.')

def general():
    count=0
    for n in (3,5,8,13):
        for _ in range(50):
            Q=orth(n)
            X=[pure(x) for x in Q.T[:3]]
            rho=[.9*x+.1*np.eye(n)/n for x in X]
            M=[x+(np.eye(n)-sum(X))/3 for x in X]
            F=[]
            for j in range(4):
                a=np.linalg.qr(Q+.013*random(n,n))[0]
                p=np.r_[1-rng.random(3)*.08,rng.random(n-3)*.5]
                F.append((a*p)@a.conj().T)
            check(rho,F,M)
            count+=1
    print(count,'noncommuting effect chains with mixed states passed.')

def drift():
    # The two-level phase can revive exactly at every scheduled check.
    N=2
    F=[np.diag([1.,0,0,1])]
    M=[pure(np.eye(4)[0]),np.eye(4)-pure(np.eye(4)[0])]
    def history(t):
        v=np.array([np.cos(t),0,0,-1j*np.sin(t)])
        z=np.array([-1j*np.sin(t),0,0,np.cos(t)])
        return [pure(v),pure(z)]
    def averaged(times):
        return list(np.mean([history(t) for t in times],axis=0))
    x=check(averaged(np.arange(8)*np.pi),F,M)
    y=check(averaged(np.arange(8)*np.pi/8),F,M)
    close(x,(0.,2.,1.))
    close(y,(.5,2.,.5))
    print('Fixed tick mean purity 1 and continuous orbit mean purity 1/2.')
    for s in (0,.001,.003,.01,.03,.1):
        print('total error %.3f   guaranteed purity %.9f'%(s,((1-s)/(1+s))**2))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    general()
    trees()
    drift()
