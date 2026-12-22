"""Operational overlap and two directional entropy tests. L=hbar=1."""
from math import asin, atan, atan2, exp, log, log1p, pi, sqrt, tan
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import ndtr

def integ(f, a, b, points=()):
    return quad(f,a,b,points=sorted(p for p in points if a<p<b),
                epsabs=3.e-10,epsrel=3.e-10,limit=200)[0]

def G(x,y,a,b):
    p=sqrt((x-a)*(b-y))
    q=sqrt((y-a)*(b-x))
    return 2*log(p+q)-log((b-a)*abs(x-y))

def screened(x,u,a,b):
    # Half-Cauchy harmonic measure, v=a-(b-a)*t^2/(1-t^2).
    s=sqrt((x-a)/(b-x))
    def weight(theta):
        t=s*tan(theta)
        num=(a-u)+(u-b)*t*t
        return (2/pi)*(log(abs(num))-log(abs(1-t*t))-log(abs(u-x)))
    cuts=[atan(1/s)]
    if u<a or u>b:
        cuts.append(atan(sqrt((u-a)/(u-b))/s))
    return integ(weight,0.,pi/2,cuts)

def binary(p,q):
    return p*log(p/q)+(1-p)*(log1p(-p)-log1p(-q))

def alarm_min(hit,K):
    return brentq(lambda a: binary(hit,a)-K,1.e-30,hit,xtol=1.e-20)

def row(x,a,b,T):
    t=atan2(sqrt(x-a),sqrt(b-x))
    return 2*pi*(t-atan(sqrt((T-b)/(T-a))*tan(t)))

def tapered(d):
    # Difference w between h0=sqrt(x(1-x)) and its chordal taper,
    # as two copies of sqrt(d)*b(x/d) on opposite edges.
    b=lambda x:sqrt(1-d)*x-sqrt(x*(1-d*x))
    def divided(x,y):
        return sqrt(1-d)-(1-d*(x+y))/(sqrt(x*(1-d*x))+sqrt(y*(1-d*y)))
    def square(F):
        return integ(lambda t:integ(lambda u:4*t*u*F(u*u,t*t),0.,1.),0.,1.)
    exterior=integ(lambda x:(1-x)/(sqrt((1-d)*x)+sqrt(1-d*x))**2,0.,1.)
    norm=exterior+square(lambda x,y:divided(x,y)**2)/2
    cross=square(lambda x,y:b(x)*b(y)/(1-d*(x+y))**2)
    Dw=2*d*norm-2*d**3*cross
    dm=2*d**1.5*integ(b,0.,1.)
    scale=(pi/8)/(pi/8+dm)
    deficit=scale**2*(Dw-8*dm**2)/(pi*pi/8)
    deriv=scale**2*(1+.5*log((1-d)/d))
    return deficit,deriv

if __name__=='__main__':
    a,b,T=0.,3.,5.
    for x in (.17,1.4,2.73):
        for u in (-3.1,-.11,.02,1.,2.9,3.15,5.62):
            target=G(x,u,a,b) if a<u<b else 0.
            assert abs(screened(x,u,a,b)-target)<5.e-8
    print('Interior and exterior screening checks passed.')
    print('a b maximizer m max_row N/A cap  area .999 KL_bound_area .999')
    err=.001
    W=-log(4*err*(1-err))
    for a,b in [(0.,3.),(1.,2.),(0.,4.)]:
        xm=T-sqrt((T-a)*(T-b))
        m=(sqrt(T-a)-sqrt(T-b))/(sqrt(T-a)+sqrt(T-b))
        assert abs(m-(xm-a)*(b-xm)/((b-a)*(T-xm)))<1.e-12
        V=2*pi*asin(m)
        assert abs(V-row(xm,a,b,T))<1.e-12
        for x in [xm]+[a+(b-a)*i/40 for i in range(1,40)]:
            direct=integ(lambda y:G(x,y,a,b)/(T-y),a,b,[x])
            assert abs(direct-row(x,a,b,T))<1.e-7 and direct<=V+1.e-8
        print('%g %g %.7f %.7f %.7f %.7f %.7f %.7f'%(
            a,b,xm,m,V,asin(m),W/(4*asin(m)),binary(1-err,err)/(4*pi*m)))
    cap=(1+log(6))/(6*pi)
    print('Write only in (0,3): N/A cap %.9f, necessary area %.8f'%(cap,W/(4*cap)))
    # Uniform positive write on [1,2] and opposite reset on [3,4].
    def N(a,b):
        return integ(lambda x:integ(lambda y:G(x,y,a,b),1.,2.,[x]),1.,2.)/pi
    n=N(1.,2.)
    assert abs(n-pi/8)<1.e-8
    partial=N(0.,3.)
    full=(9*log(3)-8*log(2))/pi
    assert 0<n<partial<full
    print('Uniform write: N(1,2)=%.8f N(0,3)=%.8f full=%.8f'%(n,partial,full))
    K=4*pi/3
    hit=.90
    bound=alarm_min(hit,K)
    assert abs(binary(hit,bound)-K)<1.e-8
    p_gauss=ndtr(2*sqrt(n))
    p_upper=(1+sqrt(1-exp(-4*n)))/2
    assert p_gauss<p_upper
    print('Write interval only: quadrature %.8f, upper %.8f'%(p_gauss,p_upper))
    print('At hit %.2f, forward KL alone requires false-alarm probability >= %.9f'%(hit,bound))
    print('Ideal full-line dark-free hit %.8f'%(1-exp(-4*full)))
    print('edge width  relative variance excess  derivative cost  cost - .5 log(1/excess)')
    for d in [.1,.01,.001,1.e-5,1.e-8]:
        delta,cost=tapered(d)
        residual=cost-.5*log(1/delta)
        assert 0<delta<2*d and abs(residual)<2
        print('%.1g %.9g %.7f %.7f'%(d,delta,cost,residual))
    assert abs(delta/d-8*(4*log(2)-1)/(3*pi*pi))<1.e-7
