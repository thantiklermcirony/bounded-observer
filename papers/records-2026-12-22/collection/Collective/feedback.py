"""The same potential, two incompatible stories. All time units are model updates."""
from math import exp,log,cosh,tanh,atanh,sqrt,pi,erf,comb
from fractions import Fraction as F
from itertools import product
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq,minimize_scalar
from scipy.special import gammaln,logsumexp
from scipy.linalg import solve
from scipy.stats import binom

def lc(x):
    return abs(x)+log(1+exp(-2*abs(x)))-log(2)

def test(A):
    # Conditional on B=+1. Even functions have the same expectation in the mixture.
    def avg(f):
        return quad(lambda z: f(A+sqrt(A)*z)*exp(-z*z/2)/sqrt(2*pi),
                    -13,13,epsabs=5e-14,epsrel=5e-14)[0]
    q=erf(sqrt(A/2))
    rho=avg(lambda s:tanh(s)**2)
    I=avg(lambda s:s*tanh(s)-lc(s))
    return q,rho,I,.5+q*q*(1-rho)/4

def count(q,rho,n):
    # Independent restarted triples, observing only whether endpoints agree.
    p=(1+q*q)/2
    r=(1+q*q*rho)/2
    k=int(np.ceil(n*log((1-r)/(1-p))/log((p*(1-r))/(r*(1-p)))))
    return k,(binom.sf(k-1,n,p)+binom.cdf(k-1,n,r))/2

def budget(q,rho,acc=.95):
    for n in range(1,2001):
        k,p=count(q,rho,n)
        if p>=acc:return n,k,p
    raise ArithmeticError()

def binary():
    q=F(3,5)
    p=lambda y,b:(1+q*y*b)/2
    exact={}
    for x,y,z in product((-1,1),repeat=3):
        true=sum(p(x,b)*p(y,b)*p(z,b)/2 for b in (-1,1))
        replay=(1+q*q*x*y)*(1+q*q*y*z)/8
        assert true-replay==q*q*x*z*(1-q*q)/8
        exact[x,y,z]=true,replay
    for i,j in ((0,1),(1,2)):
        for x,y in product((-1,1),repeat=2):
            assert sum(t-e for xyz,(t,e) in exact.items() if xyz[i]==x and xyz[j]==y)==0
    match=[sum(v[i] for (x,y,z),v in exact.items() if x==z) for i in (0,1)]
    acc=sum(max(v) for v in exact.values())/2
    assert acc==F(697,1250)
    assert match==[F(17,25),F(353,625)]
    print("Parity channel, agree(fixed), agree(redraw), accuracy",*match,acc)
    print("First n giving >=95% equal prior with endpoint counts, k, accuracy")
    n,k,a=budget(float(q),float(q*q))
    print(n,k,"%.9f"%a)
    assert abs(count(float(q),float(q*q),1)[1]-float(acc))<1.e-13
    # Test the same identity with a non-binary asymmetric readout.
    pri=[F(1,5),F(3,10),F(1,2)]
    z=[F(-1,2),F(1),F(-2,5)]
    assert sum(p*v for p,v in zip(pri,z))==0
    v=sum(p*a*a for p,a in zip(pri,z))
    l=sum(p*abs(a) for p,a in zip(pri,z))
    success=F(0)
    for i,j,k in product(range(3),repeat=3):
        a,b,c=z[i],z[j],z[k]
        w=pri[i]*pri[j]*pri[k]
        t=sum(w*(1+h*a)*(1+h*b)*(1+h*c)/2 for h in [-1,1])
        e=w*(1+a*b)*(1+b*c)
        assert t-e==w*a*c*(1-b*b)
        success+=max(t,e)/2
    assert success==F(1,2)+l*l*(1-v)/4
    print("Asymmetric three-symbol exact control",success)

def chain(A,N):
    # Count dynamics for N simultaneous independent redraws.
    i=np.arange(N+1)
    m=2*i/N-1
    b=gammaln(N+1)-gammaln(i+1)-gammaln(N-i+1)
    z=np.logaddexp(A*m,-A*m)
    P=np.exp(b[None,:]+N*A*np.outer(m,m)-N*z[:,None])
    l=b+N*z
    law=np.exp(l-logsumexp(l))
    flow=law[:,None]*P
    T=np.tanh(A*m)
    assert np.max(abs(flow-flow.T))<1.e-12
    assert max(abs(P.sum(axis=1)-1))<1.e-11
    assert max(abs(P@m-T))<1.e-11
    assert max(abs(N*(P@(m*m)-T*T)-(1-T*T)))<1.e-8
    v=P@(T*T)-(P@T)**2
    twice=N*(P@(P@(m*m))-(P@T)**2)
    extra=twice-1+(P@T)**2
    assert max(abs(extra-(N-1)*v))<1.e-8
    assert min(extra)>0
    # Mean passage from nearest positive fixed point to non-positive count.
    root=brentq(lambda x:tanh(A*x)-x,1.e-6,1.)
    start=int(np.argmin(abs(m-root)))
    sel=np.where(m>0)[0]
    Q=P[np.ix_(sel,sel)]
    means=solve(np.eye(len(sel))-Q,np.ones(len(sel)))
    assert max(abs(means-1-Q@means))<1.e-6
    barrier=lc(A*root)/A-root**2/2
    curv=1-A*(1-root*root)
    J=root*atanh(root)+log(1-root*root)/2
    assert abs(J-A*root**2/2+A*barrier)<1.e-11
    print("%.4f %d %.9f %.9f %.9f %.9f %.9f %d %.6f"%(A,N,root,barrier,1-A,curv,
          twice[N//2],start,means[start-sel[0]]))
    return means[start-sel[0]]

if __name__=='__main__':
    print("A, E|z|, E z^2, I(nats), single triple accuracy, endpoint pairs needed at 95%")
    for A in (.1,.5,1,1.05,2,4):
        q,r,I,a=test(A)
        assert abs((test(A+1.e-5)[2]-test(A-1.e-5)[2])/2.e-5-(1-r)/2)<1.e-8
        print("%.3f %.9f %.9f %.9f %.9f"%(A,q,r,I,a),budget(q,r)[0] if a>.525 else "-")
    opt=minimize_scalar(lambda A:-test(A)[3],bounds=(.05,6),method='bounded',options={'xatol':1.e-9})
    print("Numerical peak in Gaussian scan A %.7f accuracy %.9f"%(opt.x,-opt.fun))
    binary()
    print("Parallel redraw: A, N, m*, barrier, U''(0), U''(m*), two-step scaled variance from zero, start count, mean steps to m<=0")
    t=chain(1.05,450)
    u=chain(1.05*1.05,450)
    print("Model time ratio %.6f"%(u/t))
