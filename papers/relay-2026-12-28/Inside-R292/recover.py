"""R292. Recover an unmeasured probability while recording every slot."""
from itertools import combinations,product
from math import prod,comb
from fractions import Fraction as F
import numpy as np

def unitary(m,rng):
    a=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
    return np.linalg.qr(a)[0]

def visibility(m,r=1):
    return F(m-2*r,m)

def sharp(m,d,r,depth,rng):
    # d is real hidden memory. The intervening gates can couple to all of it.
    n=m*d
    v=unitary(n,rng)[:,0]
    init=np.outer(v,v.conj())
    Y=unitary(n,rng)
    Y=2*Y[:,:n//2]@Y[:,:n//2].conj().T-np.eye(n)
    rotations=[unitary(n,rng) for _ in range(depth)]
    bases=[unitary(m,rng) for _ in range(depth)]
    direct=init.copy()
    signed=init.copy()
    for W,B in zip(rotations,bases):
        direct=W@direct@W.conj().T
        acc=np.zeros_like(signed)
        for start in range(m):
            R=B[:,(start+np.arange(r))%m]
            P=np.kron(R@R.conj().T,np.eye(d))
            Q=np.eye(n)-P
            acc+=Q@signed@Q-P@signed@P
        signed=W@(acc/m)@W.conj().T
    eta=float(visibility(m,r)**depth)
    assert np.linalg.norm(signed-eta*direct)<1.e-10
    assert abs(np.trace(Y@signed)-eta*np.trace(Y@direct))<1.e-10

def lower(m,r,rng):
    v=np.eye(m).flatten()/np.sqrt(m)
    M=2*np.outer(v,v)-np.eye(m*m)
    for k in range(r,m-r+1):
        W=unitary(m,rng)[:,:k]
        state=np.kron(W@W.conj().T,np.eye(m))@v
        s=np.vdot(state,state).real
        bias=(np.vdot(state,M@state)/s).real
        assert abs(s-k/m)<1.e-11 and abs(bias-(2*k/m-1))<1.e-11
        assert abs(bias)<=float(visibility(m,r))+1.e-11

def adaptive(widths,rs):
    eta=prod(visibility(m,r) for m,r in zip(widths,rs))
    cases=0
    for x in (F(-1),F(-3,7),F(0),F(1,9),F(1)):
        total=F(0)
        for answers in product((0,1),repeat=len(widths)):
            chance=bias=F(1)
            for t,(m,r,answer) in enumerate(zip(widths,rs,answers)):
                # An outcome-dependent rank. Orientation has no effect.
                k=r+sum(answers[:t])%(m-2*r+1)
                size=k if answer else m-k
                chance*=F(size,m)
                bias*=F(2*size,m)-1
            total+=chance
            assert abs(bias)<=eta
            keep=(1+bias/eta)/2 if eta else F(1,2)
            assert 0<=keep<=1
            assert keep*(1+x*eta)/2+(1-keep)*(1-x*eta)/2==(1+x*bias)/2
            cases+=1
        assert total==1
    return cases

def accuracy(n,eta):
    # Bayes success, perfect versus impossible. Tie by fair coin.
    a=eta.numerator+eta.denominator
    b=eta.denominator-eta.numerator
    return F(sum((1 if 2*j==n else 2)*comb(n,j)*a**j*b**(n-j)
                 for j in range((n+1)//2,n+1)),2*(a+b)**n)

def first(eta,goal=F(19,20)):
    assert eta>0
    # Odd n=2k+1. The increment is (2p-1)*C(2k+1,k)*(pq)^(k+1).
    p=(1+eta)/2
    s=p
    k=0
    term=eta*p*(1-p)
    while s<goal:
        s+=term
        k+=1
        term*=F((2*k+1)*2,k+1)*p*(1-p)
    return 2*k+1

if __name__=='__main__':
    rng=np.random.default_rng(292)
    n=0
    for m in range(2,10):
        for r in range(1,m//2+1):
            lower(m,r,rng)
            for d in (1,2,3):
                for depth in (1,2,4,7):
                    sharp(m,d,r,depth,rng)
                    n+=1
    print(n,'random coherent memory tests, including balanced questions.')
    print(sum(adaptive(*q) for q in [([4,5,7],[1,1,2]),([2,3,4],[1,1,1]),([7,5,6,8],[3,2,1,3])]),
          'adaptive transcript simulations by rational arithmetic.')
    print(' m   r   cuts    visibility    95% trials   accuracy')
    for m,r,h in [(3,1,1),(3,1,2),(3,1,3),(4,1,1),(4,1,3),(6,1,4),(8,1,4),(12,1,4),(12,3,4)]:
        e=visibility(m,r)**h
        n=first(e)
        a=accuracy(n,e)
        assert a>=F(19,20)>accuracy(n-2,e)
        print('%2d  %2d    %d    %10s     %5d     %.7f'%(m,r,h,str(e),n,float(a)))
