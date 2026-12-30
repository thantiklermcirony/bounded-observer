"""Deterministic worst-case band checks. No sampled data."""
from math import pi, log, sin, ceil, e, exp
import numpy as np
from scipy.stats import binom

def budget(n,u,delta):
    assert n%2==1
    T=pi*(n+1) # J=1
    r=max(u,delta)
    assert 0<r<=.125
    # Maximum distance from the intended peak in normalized time.
    w=u+delta+u*delta
    p=sin(pi*w/2)**2
    exact=binom.sf(n//2,n,p)
    d=delta*np.linspace(-1,1,17)[:,None]
    t=1+u*np.linspace(-1,1,19)[None,:]
    for switch in (0,1):
        s=np.sin(pi*(switch+d)*t/2)**2
        error=binom.cdf(n//2,n,s) if switch else binom.sf(n//2,n,s)
        assert error.max()<=exact*(1+1e-9)
    m=ceil(4*e*T*(1+r))
    floor_log=-log(4)+(m-1)*log(r/2)
    ceiling_log=n*log(pi*(2+r)*r)
    assert floor_log<=log(exact)<=ceiling_log<0
    return exact, exp(ceiling_log)

print('J=1, full width w=1. Switches near 0 and 1.')
print('n  time       half-window/T   delta    chain worst    upper bound')
for n in (5,11,21,41,81):
    T=pi*(n+1)
    for delta in (0.,.01,.05,.125):
        a,b=budget(n,.5/T,delta)
        print('%d %9.4f   %10.7f    %.3f    %.5e   %.5e'%(n,T,.5/T,delta,a,b))
for n in (5,11,21,41,81):
    for u in (0,.01,.125):
        for delta in (0,.01,.125):
            if u+delta:budget(n,u,delta)
print('60 band checks including zero width and exact settings separately')
