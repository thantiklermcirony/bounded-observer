"""Bounds for the whole pointer including the controlled clock transition.
No hardware data. The clock and envelopes are sized analytically."""
from math import ceil, sqrt, pi, log, exp, acosh, sin, hypot
import numpy as np
from scipy.stats import binom
from scipy.linalg import expm


def ceil_root(value,n):
    guess=int(value**(1/n))
    while guess**n<value:guess+=1
    while (guess-1)**n>=value:guess-=1
    return guess


def floor(d, two=False):
    w=ceil_root(3**5*d**4,5)
    k=ceil_root(d**9,10)|1
    scale=2*d+3+4*w
    t=scale*(1.5 if two else .25)
    strength=pi*(k+1)/(8*t)
    assert strength<=1
    if two:
        # Free errors at the respective written times, from Medium.
        def amplitude(time):
            cw=sqrt((2*w+3)*64/(35*w))
            return cw/2*((1+sqrt(5)/3)*3*pi/(4*w)+pi*pi/(9*w*w)
                       +sqrt(2)*time*.8*3*pi**3/(2*w**3))
        free=2*hypot(amplitude(t/2),amplitude(t))
        slope=sin(pi/8)
        lam=8*pi*(sqrt(17)+sqrt(5))/(12*sqrt(7)*w)
    else:
        free=(8*sqrt(2)*pi**3*t/(3*sqrt(7)*w**3)+2*pi/(sqrt(7)*w))/2
        slope=1.
        lam=8*pi/(sqrt(7)*w)
    late=2*sqrt(log(d)/k)/slope
    assert late<1
    side=sqrt(2 if two else 1)/d
    correction=2*sqrt(pi)*lam*t/(slope*sqrt(k))
    return [w,k,t/d,(1+late)*t/d,max(0.,1-(free+side+correction)**2),strength]


def price(d,x,c=.8):
    r=2*d*(acosh(1/x)-sqrt(1-x*x))-log(x*d)
    assert r>0
    return (c*r-log(2))/log(2)


def clock_checks():
    for k in (5,11,31,63):
        j=np.arange(k)
        g=pi/4
        r=np.diag(g*np.sqrt((j+1)*(k-j)),1)
        ham=r+r.T
        for t in np.linspace(0,2,41):
            p=sin(g*t)**2
            expected=binom.pmf(np.arange(k+1),k,p)
            actual=abs(expm(-1j*t*ham)[:,0])**2
            assert np.max(abs(actual-expected))<1e-12
            for ti in (.5,1.):
                cut=ceil(k*sin(g*ti)**2)
                q=sum(actual[cut:]) if t<ti else sum(actual[:cut])
                a=1 if ti==1 else sin(pi/8)
                assert q<=exp(-k*(a*(t-ti))**2/2)+1e-12


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    clock_checks()
    print('164 free clock distributions and 328 tail comparisons passed.')
    print('model  d    w    k    planned/d   ready/d    lower bound    largest clock hop')
    for d in (10**4,10**5,10**6,10**7,10**8,10**10,10**12):
        for n in (1,2):
            w,k,t,u,b,h=floor(d,n==2)
            print('%d %12d %11d %11d %10.6f %10.6f %12.8f %12.8f'%(n,d,w,k,t,u,b,h))
    print('Conservative bits required by the entropy inequality for 90% equal-prior success')
    for x in (.5,.75,.9,.95):
        print('1024 links, %.1f%% of the leading time: %.3f bits'%(100*x,price(1024,x)))
