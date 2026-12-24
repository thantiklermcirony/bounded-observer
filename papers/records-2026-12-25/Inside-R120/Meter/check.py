"""Compact angular apparatus in the homogeneous constraint. No observed data."""
from math import sin,cos,pi,tanh,cosh,sqrt
from fractions import Fraction as Q
from itertools import product
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import loggamma

def target(w):
    u=sqrt(3*(3+w)/4-.5)
    a=1.5+w/4
    return np.array([[a+u,-w/4,0.,0.],[-w/4,a-u,0.,0.],
                     [0.,0.,.5,0.],[0.,0.,0.,.5]])
def well(x):return -2/cosh(x)**2
def test_target():
    ch=np.array([[1,1,1,1],[1,-1,-1,1],[1,-1,1,-1],[1,1,-1,-1]])/2
    assert np.array_equal(ch@ch.T,np.eye(4))
    eig=[]
    for r in np.linspace(-8,8,137):
        w=well(r)
        K=target(w)
        eig.extend(np.linalg.eigvalsh(K))
        assert abs(np.linalg.det(K)-.125)<1e-14
        for n in (1,2,6,35):
            charges=[n*np.array([a,b,-a,-b]) for a,b in product([1,-1],repeat=2)]
            H=ch@np.diag([v@K@v for v in charges])@ch.T/n**2
            assert np.max(abs(H[:2,:2]-(4*np.eye(2)+.5*w*np.array([[1,-1],[-1,1]]))))<1e-13
            assert np.max(abs(H[:2,2:]))<1e-13
    assert min(eig)>0
    print('137 metric points x four harmonics. Determinant 1/8. No mismatch amplitude.')
    print('Sample inverse metric eigenvalues between %.6f and %.6f.'%(min(eig),max(eig)))
    for p in (.1,.25,.5,1.,2.,4.,8.):
        for r in np.linspace(-8,8,99):
            z=tanh(r)
            a,b,c=(p+1j*z)/(p-1j),1j*(1-z*z)/(p-1j),-2j*z*(1-z*z)/(p-1j)
            assert abs(-2j*p*b-c+well(r)*a)<1e-13
            assert abs((a.conjugate()*(1j*p*a+b)).imag-p)<1e-13
    print('693 incoming-normalized wave and current identities.')
    for n in [1,2,6]:
        q=np.arange(512)*2*pi/512
        for p in (.1,.3,1.,2.,6.):
            # Generic normalized phase pair, not the n>1 scattering formula.
            t=(p+1j)/(p-1j)
            u,v=(1+t)/2,(1-t)/2
            prob=2*abs(u)**2*np.cos(n*q)**2+2*abs(v)**2*np.sin(n*q)**2
            assert abs(np.mean(prob*np.cos(2*n*q))-(.5-1/(p*p+1)))<1e-13
    print('15 local parity-contrast expectations checked by angular quadrature.')

def amplitudes(n,p):
    j=(sqrt(1+8*n*n)-1)/2
    if j.is_integer():
        t=1+0j
        for k in range(1,int(j)+1):
            t*=(p+1j*k)/(p-1j*k)
        return t,0.
    t=np.exp(loggamma(1+j-1j*p)+loggamma(-j-1j*p)-loggamma(1-1j*p)-loggamma(-1j*p))
    R=sin(pi*j)**2/(np.sinh(pi*p)**2+sin(pi*j)**2)
    return t,R

def edge(x,R):
    t=abs(x)-R
    if t<=0:return 1.
    if t>=1:return 0.
    s=min(t,1-t)
    z=np.exp(1/(1-s)-1/s)
    return (1 if t<=.5 else z)/(1+z)

def numerical(n,p,R=None):
    L=16 if R is None else R+1
    def rhs(x,y):
        w=well(x)*n*n
        if R is not None:w*=edge(x,R)
        return np.array([y[1],(w-p*p)*y[0]])
    phase=np.exp(1j*p*L)
    sol=solve_ivp(rhs,(L,-L),[phase,1j*p*phase],method='DOP853',rtol=3e-12,atol=2e-13,
                  max_step=.12)
    assert sol.success
    f,g=sol.y[:,-1]
    A=(f+g/(1j*p))*phase/2
    B=(f-g/(1j*p))/phase/2
    t,r=1/A,B/A
    assert abs(abs(t)**2+abs(r)**2-1)<2e-9
    return t,abs(r)**2

def scattering():
    print(' n   p     reflected(all)   transmitted 11   all 11')
    for n,p in [(1,.5),(1,2.),(2,.2),(2,.3),(3,.45),(4,.4),(6,.6),(6,1.5),(12,1.2)]:
        t,R=amplitudes(n,p)
        u,S=numerical(n,p)
        assert max(abs(t-u),abs(S-R))<2e-9
        assert abs(abs(t)**2+R-1)<2e-12
        assert abs(abs(1-t)**2/4+R/4-(1-t.real)/2)<2e-12
        print('%2d %5.2f  %14.10f  %14.10f  %12.9f'%(n,p,R/2,abs(1-t)**2/4,(1-t.real)/2))
    print('Nine direct integrations agree with the spectral formula.')
    import math
    for R in (2,4,6):
        for n in (1,2,4,6,10):
            for q in (.1,.15,.3):
                p=q*n
                t,s=amplitudes(n,p)
                u,v=numerical(n,p,R)
                assert abs(s-v)<=math.log1p(2/(q*cosh(R))**2)+2e-9
                if n==1:
                    assert abs(t-u)<=4*(1-tanh(R))/p+2e-9
                if R==6 and q<=.15:
                    if n==2:assert v/2>.204
                    if n>=4:assert v/2<.142
    print('45 compact smooth interactions passed the analytic error bounds.')

def thin():
    import math
    x,n=3,1
    seq=[]
    while n<=1000000:
        j=(x-1)//2
        assert j*(j+1)==2*n*n and x*x-8*n*n==1
        seq.append(n)
        x,n=3*x+8*n,x+3*n
    assert seq==[n for n in range(1,1000001) if math.isqrt(1+8*n*n)**2==1+8*n*n]
    print('Transparent harmonics through one million:',*seq)
    def cdf(k):
        return Q(sum(math.comb(1000,i)*k**i*(500-k)**(1000-i) for i in range(173)),500**1000)
    a,b=cdf(102),1-cdf(71)
    assert a<Q(6,1000) and b<Q(35,10000)
    print('Binomial tails at 173 of 1000, exact arithmetic: %.10f %.10f'%(float(a),float(b)))
if __name__=='__main__':
    test_target()
    scattering()
    thin()
