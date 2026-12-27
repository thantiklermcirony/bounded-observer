"""Three gap-only settings. NumPy only. Run python -B drift.py."""

from math import pi,asin,sqrt,sin,cos,log,ceil
import numpy as np

def rays(c,e,D,n):
    """Angular quadrature on a finite incoming window cut by u-v >= 2/D."""
    gap = 2/D
    assert abs(c-e) < gap < c+e
    t, w = np.polynomial.legendre.leggauss(n)
    t, w = (t+1)/2, w/2
    lo = asin((gap-e)/c)
    u = c*np.sin(lo + (pi/2-lo)*t[:, None]**2)
    span = pi/2 + np.arcsin((u-gap)/e)
    v = -e*np.cos(span*t)
    pdf = sqrt((1-c*c)*(1-e*e))/pi**2/((1-u*u)*(1-v*v))
    mass = pdf * (2*(pi/2-lo)*t*w)[:, None] * (span*w)
    mass *= 2*(u-v)/((1+u)*(1-v))
    tau, x = 2/(u-v), (u+v)/(u-v)
    a, b = tau*np.sqrt(1-u*u), tau*np.sqrt(1-v*v)
    return mass, x, tau, a, b


def bounded(c,e,D,h,n):
    mass,x,t,a,b=rays(c,e,D,n)
    prob=mass.sum()
    E=lambda y:(mass*y).sum()/prob
    A=E(np.sin(h*a)**2)
    B=E(np.sin(h*b)**2)
    C=E((1-np.cos(h*a)*np.cos(h*b))/2)
    r=sin(h*D)/(h*D)
    s=sin(2*h*D)/(2*h*D)
    drift=(B-A)/(4*h*h)
    extent=(4*C-A-B)/(4*h**4)
    elapsed=extent+(A+B)/(2*h*h)
    mean=E(x)
    x2=E(x*x)
    t2=E(t*t)
    assert (1-2*C)**2 <= (1-A)*(1-B)+1e-13
    assert r*r*x2 <= extent <= x2
    assert r*r*(t2-1) <= elapsed <= t2-1
    assert abs(2*drift-(1+s)*mean) <= (1-s)*(D-1)
    return np.array([prob,A,B,C,drift,extent,elapsed,mean,x2,t2])


def budget(D,h,drift,N,alpha):
    r=sin(2*h*D)/(2*h*D)
    err=sqrt(log(6/alpha)/(2*N))
    # On the joint coverage event, account for both sampling error and
    # subtracting a safety margin from a measured value displaced down.
    bias=(1-r)*(D-1)/2
    floor=(drift-bias-err/(h*h))*2/(1+r)
    return err,bias,floor


def signed_pair(u,v):
    """Average the four incoming configurations of two speed magnitudes."""
    acc=0.
    for a in (u,-u):
        for b in (v,-v):
            if a>b:
                acc+=(a+b)/(2*(1+a)*(1-b))
    return acc


def check_sign():
    for u in np.linspace(.01,.91,101):
        for v in np.linspace(.03,.88,51):
            if u==v:
                continue
            r,s=u*u/(1-u*u),v*v/(1-v*v)
            z=max(r,s)
            other=np.sign(u-v)*(min(r,s)+sqrt(z*(1+z))-z)
            assert abs(signed_pair(u,v)-other)<1e-12


def equal_tail(c, H, density=12):
    """Numerical illustration on a truncated log-angular domain, h=exp(-H)."""
    h=np.exp(-H)
    t,g=np.polynomial.legendre.leggauss(density)
    grid=(np.arange(H+10)[:,None]+(t+1)/2).ravel()
    weights=np.tile(g/2,H+10)
    ratio=np.exp(-grid)
    result=np.zeros(3)
    for start in range(0,len(grid),40):
        y=pi/2*ratio[start:start+40,None]
        delta=y*ratio[None,:]
        u,v=c*np.cos(y-delta),c*np.cos(y+delta)
        gap=2*c*np.sin(y)*np.sin(delta)
        invt=gap/2
        s,t=np.sqrt(1-u*u),np.sqrt(1-v*v)
        a,b=s/invt,t/invt
        X=(u+v)/gap
        weight=4*(1-c*c)/pi**2*weights[start:start+40,None]*weights*y*delta*2*gap/((1-u*u)*(1-v*v)*(1+u)*(1-v))
        # Stable difference of cosines, including the tiny-h case.
        phi=np.sinc(h*(a+b)/(2*pi))*np.sinc(2*h*X/((a+b)*pi))
        M=(X*phi)**2
        A=.5*((np.sin(h*a)/h)**2+(np.sin(h*b)/h)**2)
        result+=np.array([weight.sum(),(weight*M).sum(),(weight*(M+A)).sum()])
    P,M,T=result
    return P,M/H**2,T/H**2,M/T


if __name__=='__main__':
    check_sign()
    print('Ideal limiting gap experiment. Conditional values for a finite deadline.')
    D,h=3.,.25
    a=bounded(.9,.35,D,h,80)
    b=bounded(.35,.9,D,h,80)
    np.testing.assert_allclose(a,bounded(.9,.35,D,h,48),rtol=0,atol=1e-11)
    np.testing.assert_allclose(a,b[[0,2,1,3,4,5,6,7,8,9]]*[1,1,1,1,-1,1,1,-1,1,1],
                               rtol=0,atol=1e-11)
    print('  hit      A         B         C        drift     extent    elapsed   mean X    mean X^2  mean tau^2')
    for row in (a,b):
        print(*(f'{v:.7f}' for v in row))
    eps,bias,low=budget(D,h,a[4],9000,.05)
    print(f'9000 hits per setting, simultaneous error {eps:.7f}, bias {bias:.7f}, guaranteed lower endpoint {low:.7f}')
    assert low>0
    print('Lifetime. Ideal integrals per launch. c=.6 and h=exp(-H).')
    print('H   hit     extent/H^2   elapsed/H^2   ratio')
    c=.6
    for H in (6,12,24,48,96):
        tail=equal_tail(c,H)
        print(H,*(f'{v:.7f}' for v in tail))
    limit=4/(pi**2*c*(1-c*c)**2)
    expected=[c*c*limit,limit,c*c]
    print('Limits for the last three columns',*(f'{v:.7f}' for v in expected))
    np.testing.assert_allclose(tail,equal_tail(c,96,20),rtol=0,atol=2e-5)
    np.testing.assert_allclose(tail[1:],expected,rtol=.04,atol=0)
    print('Angular quadrature illustrates the limiting laws. No particle or detector data.')
