"""Upper tails for random conserving isometries on the four-site spectrum."""
from math import sqrt
import numpy as np
rng=np.random.default_rng(49201)

def necessary(loss,beta,m):
    h=0.
    if beta<=0:return True
    for _ in range(m):
        h=2*h+(loss*(1+h)+2*sqrt(loss*h))/beta
        if h>=1:return True
    return False

def bound(loss,m):
    a,b=0.,1.
    for _ in range(62):
        mid=(a+b)/2
        if necessary(loss,mid,m):a=mid
        else:b=mid
    return b

a=(5-sqrt(5))/20
b=.5-a
A=np.sqrt([2*a,0,2*b,0])
B=np.sqrt([0,2*b,0,2*a])
def trial(m,theta):
    weights=rng.dirichlet(np.ones(m))
    eta=np.sqrt(weights)
    x=np.zeros((4,m,2,2),complex)
    x[:,:,0,0]=np.outer(A,eta)
    x[:,:,0,1]=np.outer(B,eta)
    charge=np.array([0,1,0,1])
    for c in range(m+1):
        for k in range(2):
            I,J=np.where(np.add.outer(charge,np.arange(m))==c)
            use=(I//2==k)
            N=2*sum(use)
            h=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N))
            val,Q=np.linalg.eigh(h+h.conj().T)
            W=(Q*np.exp(1j*theta*val))@Q.conj().T
            x[I[use],J[use]]=(W@x[I[use],J[use]].reshape(N,2)).reshape(-1,2,2)
    d=abs(np.vdot(x[:,:,:,0],x[:,:,::-1,1]).real)
    success=np.einsum('ijkl,j->ikl',x,eta)
    fail=x-success[:,None,:,:]*eta[None,:,None,None]
    loss=np.sum(abs(fail)**2,axis=(0,1,2))
    eps=loss.mean()
    for i in [0,1]:
        beta=np.sum(abs(success[charge!=i,:,i])**2)
        delta=loss[i]
        assert beta<=bound(delta,m)+1e-9
        tail=0.
        for p in (weights[::-1] if i==0 else weights):
            assert beta*(tail+p)<=2*beta*tail+delta*(1+tail)+2*sqrt(delta*tail)+1e-10
            tail+=p
        assert np.isclose(tail,1)
    assert d<=sqrt(2*eps*(1/weights[0]+1/weights[-1]))+1e-9
    assert d<=2*sqrt(bound(2*eps,m))+eps+1e-9
    assert d<=2*(6**(m-1)*eps)**(1/(4-2.**(2-m)))+eps+1e-9
    return d,eps

tests=[trial(m,t) for m in range(2,11) for t in [1e-6,.0002,.02,.3,2.] for _ in range(7)]
print(len(tests),"conserved rotations. All tail constraints and contrast bounds checked.")
print("m    estimated contrast bound from the recurrence at average loss 1e-8")
for m in [2,3,4,6,8,12]:
    x=min(1,2*sqrt(bound(2e-8,m))+1e-8)
    print("%2d   %.7f"%(m,np.ceil(x*1e7)/1e7))
print("Bisection values use floating arithmetic, not certified intervals.")

# Round square roots upward on a rational grid. Use binary search only
# to choose candidates and verify exclusion by exact inequalities.
from fractions import Fraction as F
from math import isqrt
def root_up(x):
    q=10**30
    return F(isqrt(x.numerator*q*q//x.denominator)+1,q)
def exclude(e,m,c):
    loss=2*e
    beta=((c-e)/2)**2
    assert 0<beta<1
    v=F(0)
    for j in range(m):
        v=2*v+(loss*(1+v)+2*root_up(loss*v))/beta
        # Round the tail ceiling upward to avoid huge denominators.
        grid=10**24
        v=F(-(-v.numerator*grid//v.denominator),grid)
    return v<1
print("Certified contrast ceilings. A dash means retain only the trivial limit.")
print("loss             m=2       m=3       m=4       m=6")
for e in [F(1,100),F(1,10000),F(1,10**6),F(1,10**8)]:
    row=[]
    for m in [2,3,4,6]:
        c=F(int(np.ceil((2*sqrt(bound(2*float(e),m))+float(e))*10000))+1,10000)
        if c>=1:row.append("     -")
        else:
            assert exclude(e,m,c)
            row.append("%.4f"%float(c))
    print("%-14s"%str(e),"   ".join(row))
