"""Local field comparator, synthetic calibration and failure tests."""
from math import cos,cosh,exp,log,sqrt,sinh,tanh,pi,sin
from random import Random
rng=Random(352887)
def D(f,s,h):
    return (f(s+h)+f(s-h))/(2*f(s))
def check():
    for K in [-1,0,1]:
        f={-1:cosh,0:lambda x:1.,1:cos}[K]
        for _ in range(128):
            # A different clock speed, volume and unknown detector setting in each triple.
            gain=exp(rng.uniform(-6,6))
            p,q=exp(rng.uniform(-3,3)),exp(rng.uniform(-3,3))
            s=rng.uniform(.2,.7)
            h=rng.uniform(.01,.1)
            def observed(t):
                v=1+rng.random()
                rate=.1+rng.random()
                return sqrt((rate*gain*p/v)/(rate*q/(v*f(t)**2)))
            assert abs(D(observed,s,h)-f(h))<2e-14
            assert abs(D(observed,s,2*h)-(2*D(observed,s,h)**2-1))<2.e-14
        print('row',K,'128 triples and held-out spacings passed.')
    for _ in range(128):
        lam=rng.uniform(.1,2)
        a,b=rng.uniform(.1,2),rng.uniform(.1,2)
        f=lambda x:a*exp(lam*x)+b*exp(-lam*x)
        u=lambda x:sqrt(1-D(f,.5,x)**(-2))
        h=rng.uniform(.01,.1)
        k=sqrt(2)*h
        assert abs(u(h+k)-(u(h)+u(k))/(1+u(h)*u(k)))<1e-10
        assert abs(u(h)-tanh(lam*h))<1e-10
    print('128 asymmetric hyperbolic profiles passed.')
    # D_h exact alias, D_2h exact alias, D_k nearly so.
    h=.25
    k=sqrt(2)*h
    rho=.08
    print('cycles   second-spacing residual sampled   analytic upper bound   K at origin')
    for n in (1,2,5,12,29,70,169,408,985,2378):
        f=lambda x:cosh(x)*(1+rho*cos(2*pi*n*x/h))/(1+rho)
        bound=cosh(k)*2*pi*rho/(1-rho)*abs(n*sqrt(2)-round(n*sqrt(2)))
        s=[rng.uniform(-1,1) for _ in range(1200)]
        e=max(abs(D(f,x,k)-cosh(k)) for x in s)
        assert e<=bound+1.e-10
        assert max(abs(D(f,x,h)-cosh(h)) for x in s)<2e-10
        assert max(abs(D(f,x,2*h)-cosh(2*h)) for x in s)<2e-10
        curv=-1+rho*(2*pi*n/h)**2/(1+rho)
        assert curv>0
        print('%5d         %.6e               %.6e       %.5e'%(n,e,bound,curv))
    assert bound<1.e-4
    print('The rival has positive curvature at the origin. All h and 2h checks still pass.')
    for e in [1.,1/8,1/32,1/128]:
        h=e/128
        # Consistent local triple inside the post-pulse plateau.
        center=13*e/64
        eta=h*h/16
        bound=(1+eta)/(1-eta)
        assert D(cosh,center,h)/bound>bound and D(cos,center,h)*bound<1/bound
        print('e = 1/%3d   spacing %.9g   allowed relative error in M %.4e'%(1/e,h,eta))
    print('The spacing example tests the comparator only. It assumes a usable post-pulse window.')
def finite():
    from fractions import Fraction as F
    def comp(x,j):
        return [(x[i-j]+x[i+j])/(2*x[i]) for i in range(j,len(x)-j)]
    x=list(map(F,(3,3,2,2,2,2,3,3)))
    c,d=F(5,4),F(3,2)
    assert comp(x,2)==[c]*4 and comp(x,3)==[d]*2
    assert len(set(comp(x,1)))>1
    p,q=2*c*x[6]-x[4],2*d*x[5]-x[2]
    assert (p,q,(p-q)/(p+q))==(F(11,2),F(4),F(3,19))
    print('Eight entries pass. Ninth forecasts',p,'and',q,'with disjoint tolerance below',(p-q)/(p+q))
    for r in (F(21,20),F(4,3),F(2)):
        x=[r**i for i in range(8)]
        a=(r+1/r)/2
        c=2*a*a-1+F(1,100000)
        x[0],x[1]=2*c*x[2]-x[4],2*c*x[3]-x[5]
        x[6],x[7]=2*c*x[4]-x[2],2*c*x[5]-x[3]
        assert 0<x[0] and all(l<r for l,r in zip(x,x[1:]))
        assert comp(x,2)==[c]*4 and comp(x,3)==[(2*c-1)*a]*2
        assert len(set(comp(x,1)))>1
    def band(x):
        lo,hi=min(comp(x,2)),max(comp(x,2))
        l,h=min(comp(x,3)),max(comp(x,3))
        assert lo>F(1,2)
        L,U=l/(2*hi-1),h/(2*lo-1)
        assert all(L<=q<=U for q in comp(x,1)[2:5])
        assert 2*L**2-1<=hi and 2*U**2-1>=lo
        assert l*l<=(2*hi-1)**2*(hi+1)/2 and h*h>=(2*lo-1)**2*(lo+1)/2
    for j in range(-32,97):
        a=1+F(j,1000)
        x=[1,a]
        for i in range(7): x.append(2*a*x[-1]-x[-2])
        x=x[4:0:-1]+x[:5]
        assert min(x)>0 and comp(x,1)==[a]*7
        assert comp(x,2)==[2*a*a-1]*5 and comp(x,3)==[4*a**3-3*a]*3
        band(x)
        band([v*(1+F(rng.randint(-20,20),10000)) for v in x])
    lo=F(124,100)
    assert (2*lo-1)**2*(lo+1)/2>F(151,100)**2
    print('Three increasing rivals, 129 exact grids, 129 perturbed rational grids and incompatible bands passed.')
if __name__=='__main__':
    check()
    finite()
