"""Static quantum stations. Bounds and independent model checks, no observed data."""
from itertools import product
from fractions import Fraction as Q
from math import pi, sqrt, exp
import numpy as np
from numpy.polynomial.legendre import leggauss

# Certified upper endpoints for w=ell=1.
d0=Q(384,10**6)
p=Q(22,7)
a=1-Q(8,3)*d0
c=Q(351,1000)
assert p/8192 < d0
assert Q(35,18)*Q(40,9)<(c*c*24*a**3)**2
assert 100*(d0*(4*c+p))**2<Q(305,10**6)
vac=100*d0**2*40*p/(9*24*a*a)
assert 2048**2+p**2<((Q('4096.005')-vac)/2)**2
assert 1+300+100*d0<Q('301.04')
print('100 stations: failure < .000305, initial energy < 4096.005, deadline 301.04')

def profile(x):
    u=np.clip(x,0.,1.)
    b=u-2/(3*pi)*np.sin(2*pi*u)+1/(12*pi)*np.sin(4*pi*u)
    bp=(2/3)*(1-np.cos(2*pi*u))**2
    bpp=8*pi/3*(1-np.cos(2*pi*u))*np.sin(2*pi*u)
    return b,bp,bpp

def constants(d):
    m=1-8*d/3
    return sqrt(sqrt(35*40/162)/(24*m**3)),81*(d/pi)**2/12800

def total(n,k):
    d=pi/(4*k)
    c,e=constants(d)
    error=n*(d*(4*c+pi))**2
    cost=2*sqrt(k*k+pi*pi)+n*d*d*40*pi/216/(1-8*d/3)**2
    return error,cost,n*e/4
for n in (1,4,16,100,400,10000):
    k=sqrt(n)*204.8
    err,energy,floor=total(n,k)
    assert err<.000312 and floor>0
    print('n %5d  k %8.1f  failure upper %.9f  energy upper %12.6f  vacuum exponent %.6g'%
          (n,k,err,energy,floor))
# A two-sided phase target, with +Y for rail 1 and -Y for rail 0.
for n in range(1,12):
    for b in (0,1):
        vec=np.array([1j if b==i else 1. for i in (0,1)])
        assert abs(np.vdot(vec,np.array([-1j*vec[1],1j*vec[0]]))/2-(2*b-1))<1e-14
        dist=np.array([z.count(b) for z in product((0,1),repeat=n)])
        assert np.mean((dist-n/2)**2)==n/4
        for phi in (0,.7,pi/2,2.7):
            amp=np.mean(np.exp(1j*dist*(phi-pi/2)))
            assert abs(abs(amp)**2-((1+np.sin(phi))/2)**n)<1e-12
print('11 binary-register sizes checked on both rails, including the centered variance')

def coord(x,d,starts):
    y=x.copy()
    a=np.ones_like(y)
    for j,A in enumerate(starts):
        b,bp,_=profile(x-A-j*d)
        y-=d*b
        a-=d*bp
    return y,a

def propagation():
    # Two rails, all 32 memory branches. Direct composition of the five local maps.
    starts=2.+3*np.arange(5)
    for d in (.01,.2,.25):
        for z in product((0,1),repeat=5):
            for rail in (0,1):
                sites=starts[np.array(z)==rail]
                grid=np.linspace(-1,18,3001)
                y=grid.copy()
                v=np.ones_like(y)
                for a in sites:
                    b,bp,_=profile(y-a)
                    v*=1-d*bp
                    y-=d*b
                exact,speed=coord(grid,d,sites)
                assert np.max(abs(y-exact))<1e-12 and np.max(abs(speed-v))<1e-12
                assert np.min(np.diff(y))>0 and np.min(v)>=1-8*d/3-1e-12
                for a in starts:
                    mask=grid<a
                    # For every test point before this front all downstream settings drop out.
                    short,rate=coord(grid[mask],d,sites[sites<a])
                    assert np.max(abs(y[mask]-short))<1e-12
                    assert np.max(abs(v[mask]-rate))<1e-12
                late=(starts[-1]+2+5*d)+np.linspace(-1,0,101)
                xx,rate=coord(late,d,sites)
                assert np.max(abs(xx-(late-d*len(sites))))<1e-12
                assert np.max(abs(rate-1))<1e-12
    print('192 branch/rail/delay profiles, 960 pre-front checks and 192 final translations passed')
propagation()

def hs(n,d,m):
    # Direct real-space kernel. Unit-width stations, finite gaps and both infinite tails.
    starts=np.arange(n)*2.
    def grid(order):
        x,w=leggauss(order)
        x=(x+1)/2
        w=w/2
        bounds=[t for j,A in enumerate(starts) for t in (A+j*d,A+1+j*d)]
        nodes=[-x/(1-x),bounds[-1]+x/(1-x)]
        weights=[w/(1-x)**2]*2
        for a,b in zip(bounds,bounds[1:]):
            nodes.append(a+x*(b-a))
            weights.append(w*(b-a))
        y=np.concatenate(nodes)
        g,gp=coord(y,d,starts)
        return y,g,gp,np.concatenate(weights)
    x,g,a,v=grid(m)
    y,h,b,w=grid(m+1)
    D=1/(x[:,None]-y)-np.sqrt(a[:,None]*b)/(g[:,None]-h)
    return v@(D**2@w)/(4*pi*pi)

for n,d in [(1,.03),(1,.08),(2,.11),(4,.19)]:
    c,e=constants(d)
    small=hs(n,d,48)
    z=hs(n,d,88)
    assert abs(small-z)<1e-7 and n*e < z < n*(d*c)**2
    print('kernel n %d  delay %.2f   lower %.7g   quadrature %.7g   upper %.7g'%
          (n,d,n*e,z,n*(d*c)**2))
x,w=leggauss(72)
b,bp,bpp=profile((1+x)/2)
assert abs(w@bp**2/2-35/18)<1e-10
assert abs(w@bpp**2/2-40*pi*pi/9)<1e-10
for d in (.001,.02,.12,.25):
    e=w@(d*bpp/(1-d*bp))**2/2/(48*pi)
    assert 0<e<d*d*40*pi/(9*48*(1-8*d/3)**2)

rng=np.random.default_rng(122)
for _ in range(120):
    def slater():
        h=rng.normal(size=(12,6))+1j*rng.normal(size=(12,6))
        u=np.linalg.qr(h)[0]
        return u,u@u.conj().T
    a,p=slater()
    b,q=slater()
    overlap=abs(np.linalg.det(a.conj().T@b))
    assert overlap<=exp(-np.linalg.norm(p-q)**2/4)+1e-12
print('Four stress integrals and 120 finite Slater determinant comparisons passed')

def carrier(k,n,m):
    dp=pi/m
    p=np.arange(int(max(16384,4*k)/dp))*dp
    def density(q):
        return dp/pi*(2*pi*np.cos(q/2)/(pi**2-q*q))**2
    w=density(p-k)+density(-p-k)
    w[0]/=2
    assert abs(w.sum()-1)<1e-9 and k<p@w<sqrt(k*k+pi*pi)
    v=np.fft.irfft(np.fft.rfft(w,2*len(w))**2,2*len(w))
    freq=np.arange(len(v))*dp
    fail=v@(1-((1+np.sin(freq*pi/(4*k)))/2)**n)
    assert 0<fail<n*(pi*pi/(4*k))**2
    return fail
for k,n in [(256,4),(512,32),(2048,100)]:
    a=carrier(k,n,16)
    b=carrier(k,n,32)
    assert abs(a-b)<1e-9
    print('Two-excitation phase comparison  n %3d  k %4d  failure %.9f'%(n,k,b))
print('The spectral comparison omits vacuum excitations. The analytic upper bound includes them.')
for _ in range(200):
    left,right=rng.uniform(0,40,size=(2,20))
    E=left+right
    K=left-right
    X,Y=rng.normal(size=(2,20))+1j*rng.normal(size=(2,20))
    d=10**rng.uniform(-6,-.6)
    val=abs(np.vdot(X,np.expm1(1j*d*K)*Y))
    bound=d*sqrt((E@abs(X)**2)*(E@abs(Y)**2))
    assert val<=bound
for n in (1,10,100,1000):
    for eps in (.15,.01,.0001,.000001):
        k=6*sqrt(n/eps)
        err,energy,exponent=total(n,k)
        necessary=9*(1-2*eps)*sqrt(n/-np.log1p(-eps))/(sqrt(51200)*pi)
        assert err<eps and necessary < energy < 13*sqrt(n/eps)
        assert 1-2*eps<energy*pi/(4*k)
print('200 relative translation inequalities and 16 simultaneous error/energy scalings passed')
