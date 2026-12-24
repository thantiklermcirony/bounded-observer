"""Operator identities, adversarial memories, and finite sampling costs."""
from math import log, log1p, ceil, sqrt
from fractions import Fraction as F
import numpy as np
from numpy.linalg import eigh, norm, eigvalsh
rng=np.random.default_rng(9104)
def dag(a):return a.conj().T
def rand(n,m):return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
def unit(n):return np.linalg.qr(rand(n,n))[0]
def apply(ks,x):return sum(k@x@dag(k) for k in ks)
def petz(ks):
    s=sum(k@dag(k) for k in ks)
    lam,v=eigh(s)
    sel=lam>1e-11
    t=(v[:,sel]/np.sqrt(lam[sel]))@dag(v[:,sel])
    a=[dag(k)@t for k in ks]
    h=[]
    for i,k in enumerate(ks):
        h.append(a[i]@k)
        for j in range(i):
            x=a[i]@ks[j]
            h.extend([(x+dag(x))/sqrt(2),1j*(x-dag(x))/sqrt(2)])
    return a,h
def test(ks):
    d=ks[0].shape[1]
    eye=np.eye(d)
    r,h=petz(ks)
    assert norm(apply(h,eye)-eye)<1e-9
    assert max(norm(x-dag(x)) for x in h)<1e-10
    z=unit(d)
    f=np.fft.fft(eye)/sqrt(d)
    x=z@f
    a=[k-k.trace()/d*eye for k in h]
    size=sum(norm(k)**2 for k in a)
    cap=sum(np.ptp(eigvalsh(k))**2 for k in h)/4
    assert cap<=size/2+1e-9
    for y in [x,unit(d)]:
        sigma=norm(abs(dag(z)@y)**2-1/d,2)
        g=(1-sigma)/2
        total=0
        for u in (z,y):
            e=1-sum(norm(np.diag(dag(u)@k@u))**2 for k in h)/d
            loss=sum(norm(k)**2-norm(np.diag(dag(u)@k@u))**2 for k in a)
            assert abs(d*e-loss)<1e-9
            total+=loss/2
            if ks[0].shape[0]==d:
                guess=sum(norm(np.diag(dag(u)@k@u))**2 for k in ks)/d
                assert guess**2<=1-e+1e-9
        assert g*size<=total+1e-9
    w=rand(d,d)
    rho=w@dag(w)
    rho=rho/rho.trace()
    assert norm(apply(r,apply(ks,rho))-apply(h,rho))<1e-9
    bracket=sum(2*k@rho@k-k@k@rho-rho@k@k for k in a)/2
    assert norm(apply(h,rho)-rho-bracket)<1e-9
    variance=sum((np.trace(rho@k@k)-np.trace(rho@k)**2).real for k in h)
    assert -1e-9<variance<=cap+1e-9
count=0
for d in (2,3,4,8,17):
    for k in (1,2,4):
        for m in [d,d+2]:
            for _ in range(8):
                test(np.split(np.linalg.qr(rand(k*m,d))[0],k))
                count+=1
    test([np.eye(d)[:,[0]]@np.eye(d)[[i],:] for i in range(d)])
    count+=1
print(count,'channel checks passed, including rectangular outputs and singular support')
print('Qubit amplitude damping, Y axis. Lower bound / certificate approaches 1')
for p in (0.5,0.1,0.01,0.0001,0.000001):
    y=np.array([[1,1],[1j,-1j]])/sqrt(2)
    ks=[y@k@dag(y) for k in [np.diag([1,sqrt(1-p)]),np.array([[0,sqrt(p)],[0,0]])]]
    for b in (np.eye(2),np.array([[1,1],[1,-1]])/sqrt(2)):
        success=sum(norm(np.diag(dag(b)@k@b))**2 for k in ks)/2
        assert abs(success-(1+sqrt(1-p))/2)<1e-12
    delta=(1-sqrt(1-p))/2
    print('p=%.6f  ratio=%.8f'%(p,p/(1+p)/(2*(2*delta-delta**2))))
print('Target 1%, false acceptance at most 5%, certain ideal pass')
for d in (2,4,17,64):
    tau=F(1,100)
    p=float(tau/(1-tau))
    n=ceil(2*log(.05)/log1p(-float(tau)/d))
    if d==17:
        b=1-tau/d
        assert b**n<=F(1,400)<b**(n-1)
    lower=d*(1+sqrt(1-p))**2/p*(1-sqrt(.05))**2
    print('d=%2d   lower %.6f, at least %d   sufficient %d'%(d,lower,ceil(lower),n))
# Check the integer rounding at d=17 by directed rational bounds on radicals.
p=F(1,99)
a,b=F(9949366763,10**10),F(9949366764,10**10)
c,e=F(2236067977,10**10),F(2236067978,10**10)
assert a*a<1-p<b*b and c*c<F(1,20)<e*e
lo=17*(1+a)**2/p*(1-e)**2
hi=17*(1+b)**2/p*(1-c)**2
assert ceil(lo)==ceil(hi)
for g in [.25,.313030615433,.375,.453125,.5]:
    print('d=17 gap %.6f    sufficient %d'%(g,ceil(2*log(.05)/log1p(-2*g*.01/17))))
