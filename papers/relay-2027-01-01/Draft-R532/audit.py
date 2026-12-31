"""Seminorm, copy and restricted-effect controls. No experiment."""
from fractions import Fraction as F
import itertools
import numpy as np
rng=np.random.default_rng(5320)
tol=1e-9

def check(d,k,m):
    def rand(a,b):
        return rng.normal(size=(a,b))+1j*rng.normal(size=(a,b))
    V=np.linalg.qr(rand(m*d,d))[0].reshape(m,d,d)
    E=V.conj().transpose(0,2,1)@V
    assert np.allclose(sum(E),np.eye(d))
    pi=rng.uniform(.1,1,m)
    pi/=pi.sum()

    Y=[]
    for i in range(k):
        T=rand(d,rng.integers(1,d+1))
        R=T@T.conj().T
        Y.append(R/np.trace(R))
    h=rng.uniform(0,1,k)
    h/=h.sum()
    rho=sum(x*t for x,t in zip(Y,h))
    A=np.array([[np.trace(e@x).real for e in E] for x in Y])
    a=h@A
    g=np.array([np.trace(e@rho@rho).real for e in E])
    bad=rng.integers(0,2,size=(k,m))
    p=h@bad
    q=h@(bad*A)
    assert np.all(a>=g-tol)
    assert np.all(q<=a+tol)
    assert np.all(g<=(np.sqrt(p*q)+np.sqrt(np.maximum(0,(1-p)*(a-q))))**2+tol)
    I=max(0,1-sum(g))
    C=sum((a-pi)**2/pi)
    assert abs(C+1-sum(a*a/pi))<tol
    assert np.sqrt(p@a) <= np.sqrt(q.sum())+np.sqrt(I)+tol
    assert np.sqrt(p@pi) <= np.sqrt(q.sum())+np.sqrt(I)+np.sqrt(C)+tol
    for z in [.01,.5,2,100]:
        assert z*(p@a)<=(z+z*z)*sum(q)+(1+z)*I+tol

def failed():
    r=(F(1),F(0))
    s=(F(1,2),F(1,2))
    for x,y in itertools.product([r,s],repeat=2):
        for sign in [-1,1]:
            a,b=[(i+j)/2+sign*i*j for i,j in zip(x,y)]
            assert a>=b>=0
    eff=lambda x:(x[0]-x[1],2*x[1])
    assert eff(r)==(1,0) and eff(s)==(0,1)
    avg=[(i+j)/2 for i,j in zip(r,s)]
    assert eff(avg)==s and 1-sum(i*i for i in avg)==F(3,8)<F(1,2)
    print('restricted positive effects defeated the extension: 1/2 > 3/8')
    # Conditional on the same U, two orthogonal states in equal proportions.
    H=np.diag([.5,.5])
    assert (1-np.trace(H@H))/2==.25
    print('independent swap minus = 1/4, same pure branch repeated = 0')

if __name__=='__main__':
    for _ in range(120):
        for d in (1,2,3,5):
            check(d,7,6)
    print('480 quantum ensembles with six-effect index checks passed')
    failed()
