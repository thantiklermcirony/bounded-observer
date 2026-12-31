"""Stress tests of support capacity and a finite-error intervention test."""
from itertools import product
from math import sqrt,sin,cos,pi,ceil,log
import numpy as np
from ladder import trial,selected,ladder,tol


def integer_cases():
    total=0
    for m in range(3,10):
        for k in range(1,(m-1)//2+1):
            for r in product(range(4),repeat=m-2*k):
                s=sum(r)
                required=sum(max(r[max(i-2*k,0):i+1]) for i in range(m))
                assert required>=s+2*k*max(r)
                assert m*s<=(m-2*k)*required
                total+=1
    print('Exhaustive multiplicity profiles checked',total)


def shots():
    # Two polarized probes with k equal inputs per group, fresh apparatus per run.
    n=ceil(log(200)/(2*.02**2))
    assert n==6623
    print('Trials per direction at 99 percent joint confidence, 0.02 one-sided error',n)
    # Independent second protocol with four probabilities and two-sided intervals.
    delta=sqrt(.001)+2*sqrt(.001)
    lower=.5-2*(.01+delta)**2-delta
    assert lower>.383
    print('Illustrative two-pair disagreement lower bound, rounded down',int(lower*1e4)/1e4)


def random_block(E,rng):
    es=np.r_[E,E+1]
    R=np.zeros((len(es),len(es)),complex)
    for level in np.unique(es):
        I=np.where(es==level)[0]
        A=rng.normal(size=(len(I),len(I)))+1j*rng.normal(size=(len(I),len(I)))
        R[np.ix_(I,I)]=np.linalg.qr(A)[0]
    return R


def mass(R,E,rho,k):
    h=len(E)
    def prob(B):
        C=np.linalg.matrix_power(B,k)
        return np.trace(C@rho@C.conj().T).real
    total=prob(R[:h,h:])+prob(R[h:,:h])-1
    values=np.bincount(E)
    dim=sum(min(values[i-k:i+k+1]) for i in range(k,len(values)-k))
    assert dim*len(values)<=h*max(0,len(values)-2*k)
    ev=np.linalg.eigvalsh(rho)[::-1]
    assert sum(ev[:dim])+tol>=total
    return total,dim


def table(R,E,x,angle):
    h=len(E)
    def B(a):
        return R[(1-a)*h:(2-a)*h,a*h:(a+1)*h]
    success=sum(np.linalg.norm(B(j)@B(i)@x)**2 for i,j in product([0,1],repeat=2))/4
    eta=1-selected(trial(R,E,x,2,0),[0,0])
    delta=sqrt(max(0,eta))+2*sqrt(max(0,1-success))
    s=trial(R,E,x,2,angle)
    p=sin(angle)**2
    law=np.array([[selected(s,[i,j]) for i in range(2)] for j in range(2)])
    ref=np.array([1-p,p])
    assert .5*np.abs(law-np.outer(ref,ref)).sum()<delta+tol
    return delta


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    integer_cases()
    shots()
    rng=np.random.default_rng(7123)
    for i in range(60):
        m=int(rng.integers(3,9))
        E=np.repeat(np.arange(m),rng.integers(1,4,size=m))
        R=random_block(E,rng)
        X=rng.normal(size=(len(E),len(E)))+1j*rng.normal(size=(len(E),len(E)))
        rho=X@X.conj().T/np.linalg.norm(X)**2
        for k in (1,2,3):
            mass(R,E,rho,k)
        table(R,E,X[:,0]/np.linalg.norm(X[:,0]),rng.uniform(0,pi))
    print('180 mass and 60 joint tests on arbitrary blocks and preparations passed.')
    for h in [5,7,9]:
        R,E,g=ladder(h,rng)
        rho=np.diag([0,0]+[1/(h-4)]*(h-4)+[0,0])
        total,dim=mass(R,E,rho,2)
        assert abs(total-1)<tol and dim==h-4
        for i in range(12):
            Q=random_block(E,rng)
            w,v=np.linalg.eigh(Q+Q.conj().T)
            small=(v*np.exp(1j*.001*w))@v.conj().T
            assert table(small@R,E,np.eye(h)[h//2],rng.uniform(0,pi))<.04
    print('3 exact rank saturations and 36 nonvacuous noisy joint tests passed.')
