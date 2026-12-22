"""A single spin reads a trapezoidal smear. L=hbar=Gamma=1."""
from math import pi,log,sqrt,exp,sin,comb,prod
from scipy.integrate import quad,solve_ivp
from scipy.special import betainc
from scipy.optimize import brentq
from numpy.polynomial.hermite_e import hermegauss
from numpy import sin as nsin
G=9*log(3)-8*log(2)
q=.2
B=pi*G/(16*q*q)
def error(A,d):
    k=d//2
    def weight(t):
        return sqrt(2/pi)*exp(-t*t/2)*betainc(k,k,sin(t*sqrt(B/A)/2)**2)
    return quad(weight,0,26,epsabs=1.e-102,epsrel=1.e-10,limit=200)[0]
def leading(d):
    k=d//2
    return comb(2*k-1,k)*prod(range(1,2*k,2))*(B/4)**k
def radius(A,d):
    v=pi*pi*(d-1)/(64*q*q*A*A)
    w=q*q
    assert 5*w+7*v<.25
    state=[1.,0.]
    for p in (v,w,v,w,0.):
        r=solve_ivp(lambda t,a:[a[1],-p/a[0]],(0.,1.),state,rtol=1.e-11,atol=1.e-13)
        assert r.success
        state=r.y[:,-1]
    assert state[0]>.5
    return state[0]

print('q %.3f  angular variance times area %.8f'%(q,B))
print('dim k    error(A=1000)  error(A=10000)   ratio   slope   leading ratio (1e6)  radius (1000)')
for d in range(2,11):
    a=error(1000,d)
    b=error(10000,d)
    z=error(1.e6,d)*1.e6**(d//2)/leading(d)
    assert abs(z-1)<.001
    print('%2d %2d %.9g %.9g %.7g %.6f %.8f %.6f'%(d,d//2,a,b,a/b,log(a/b)/log(10),z,radius(1000,d)))
print('designs at target errors. A for fixed q=.2. No optimization over signal.')
for e in (1.e-4,1.e-6,1.e-8):
    for d in (2,4,6,8):
        A=brentq(lambda w:error(w,d)-e,40.,1.e10)
        print('%.0e %d %.6f %.7f'%(e,d,A,radius(A,d)))
# Independent Gaussian quadrature of the full binomial decision with randomized ties.
nodes,weights=hermegauss(96)
for d in range(2,13):
    n=d-1
    for A in (400.,1000.,1.e5):
        p=nsin(nodes*sqrt(B/A)/2)**2
        y=sum(comb(n,i)*p**i*(1-p)**(n-i)*(.5 if 2*i==n else 1.)
              for i in range((n+1)//2,n+1))
        assert abs((weights@y)/sqrt(2*pi)/error(A,d)-1)<1.e-9
print('33 independent quadrature and tie checks passed.')
for A in (600,1200,2400):
    d=A+1
    bound=2*exp(-A*pi*pi/(18*B))+exp(-A/8)
    print('n=A %d radius %.8f analytic error ceiling %.8g'%(A,radius(A,d),bound))
