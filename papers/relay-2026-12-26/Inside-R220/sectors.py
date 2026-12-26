"""Compare block formula with direct partial trace, then with its limit."""
from math import sqrt,exp,factorial
import numpy as np
from scipy.stats import binom
from scipy.special import ndtr
from scipy.integrate import quad

def curve(n,lam,y=(0.,),weights=(1.,)):
    a=sqrt(lam*(4*n+1))/(2*n+1)
    def f(x):
        return sum(w*exp(-.5*(x-k)**2) for k,w in zip(y,weights))/sqrt(2*np.pi)
    def integrand(x):
        h=(f(x-a)+f(x+a))/2
        return sqrt(max(0.,h*h-exp(-lam)*f(x)**2))
    return quad(integrand,-12-a,max(y)+12+a,epsabs=1e-13,epsrel=1e-13)[0]

def direct(N,amps,F):
    # Basis |k in memory 1, h in memory 2, j in reference>, columns index losses.
    basis=[(k,h,j) for j in range(N+1) for k in range(N-j+1) for h in range(N-j-k+1)]
    def state(x,y):
        psi=np.zeros((len(basis),N+1),complex)
        z=sqrt(1-x*x-y*y)
        for row,(k,h,j) in enumerate(basis):
            l=N-j-h-k
            c=factorial(N-j)/(factorial(k)*factorial(h)*factorial(l))
            psi[row,l]=amps[j]*sqrt(c)*x**k*y**h*z**l
        rho=psi@psi.T.conj()
        assert abs(np.trace(rho)-1)<1e-12
        return rho
    return np.sum(abs(np.linalg.eigvalsh(state(*F[0])-state(*F[1]))))/2

def formula(N,p0,p1,r,jw,counts):
    s=r+sqrt((1-p0)*(1-p1))
    def P(q,w):
        return sum(weight*w**(N-j)*binom.pmf(counts-j,N-j,q) for j,weight in jw)
    h=(P(p0,1.)+P(p1,1.))/2
    c=P(r/s,s)
    assert abs(h.sum()-1)<1e-8 and np.min(h-c)>-1e-12
    return np.sqrt(np.maximum(0.,h*h-c*c)).sum(),sqrt(1-s**(2*N))

def test():
    rng=np.random.default_rng(220)
    for N in range(1,8):
        for t in range(6):
            amps=rng.normal(size=N+1)+1j*rng.normal(size=N+1)
            amps/=np.linalg.norm(amps)
            F=rng.uniform(.09,.6,(2,2))
            p0,p1=(F**2).sum(axis=1)
            r=F[0]@F[1]
            d,cap=formula(N,p0,p1,r,list(enumerate(abs(amps)**2)),np.arange(N+1))
            assert abs(d-direct(N,amps,F))<2e-12 and d<=cap+1e-12
    print('42 finite-sector density matrices agreed with (3), random complex phases included.')
    for n in (1,2,3,4):
        lam=1.
        eta=(4*n+1)/(2*n+1)**2
        count=2*ndtr(sqrt(eta*lam))-1
        fock=curve(n,lam)
        pair=curve(n,lam,[0,2],[.5,.5])
        cap=sqrt(1-exp(-lam))
        assert 0<count<fock<pair<cap
        print('n=%d success at lambda=1, count %.6f Fock %.6f pair %.6f cap %.6f'%
              (n,*[(1+x)/2 for x in (count,fock,pair,cap)]))
    # Synthetic admissible port parameters, exact sector formula in a wide count window.
    for N in (10**4,10**6,10**8):
        n=3
        p=N**(-.33)
        d2=1/N
        delta=sqrt(13/49*p*d2)
        sigma=sqrt(N*p)
        r=p-d2/2
        assert r*r<=(p-delta)*(p+delta)
        j=round(2*sigma)
        k=np.arange(max(0,int(N*p-15*sigma)),min(N+1,int(N*p+18*sigma)))
        val,cap=formula(N,p-delta,p+delta,r,[(0,.5),(j,.5)],k)
        limit=curve(n,1.,[0,2],[.5,.5])
        assert val<=cap and abs(val-limit)<.02
        print('N=%d two-point D %.7f limit %.7f'%(N,val,limit))
    assert abs(val-limit)<.0005

if __name__=='__main__':test()
