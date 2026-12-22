"""Independent numerical energy predictions for the neighboring charges."""
import numpy as np
from scipy.optimize import root
from scipy.special import loggamma
from pathlib import Path
import sys
from flint import arb
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Charge'))
from finite import rigorous_phase, pi
from simulate import plan
def level(N,M,xi,modified):
    assert N%2==1
    g=np.arange(N)-(N-1)/2
    L=M/xi
    def residual(x):
        d=x[:,None]-x[None,:]
        t=1j*d/(2*np.pi)
        f=4*(loggamma(1+t)-loggamma(.5+t)).imag
        if modified:f+=8*np.arctan(np.sinh(d)/np.sinh(np.pi))
        return L*np.sinh(x)+f.sum(1)-2*np.pi*g
    from scipy.special import digamma
    def jac(x):
        d=x[:,None]-x[None,:]
        z=1j*d/(2*np.pi)
        f=2/np.pi*(digamma(1+z)-digamma(.5+z)).real
        if modified:
            b=np.sinh(np.pi)
            f+=8*b*np.cosh(d)/(b*b+np.sinh(d)**2)
        return np.diag(L*np.cosh(x)+f.sum(axis=1))-f
    arr=root(residual,np.arcsinh(2*np.pi*g/L),jac=jac,options={'xtol':1e-11}).x
    for _ in range(3):arr-=np.linalg.solve(jac(arr),residual(arr))
    x=[arb(format(v,'.16f')) for v in arr]
    assert all(x[i]<x[i+1] for i in range(N-1))
    l=arb(M)/arb(str(xi))
    r=[l*t.sinh()-pi*(2*i+1-N) for i,t in enumerate(x)]
    mode='modified' if modified else 'reference'
    for i in range(N):
        for j in range(i):
            p=rigorous_phase(x[i]-x[j],mode)
            r[i]+=p
            r[j]-=p
    assert all(abs(e)<l*arb('1e-11') for e in r)
    return sum((t+arb(0,'1e-11')).cosh() for t in x)
def centered(Q,M,xi,modified):
    val=(level(Q+1,M,xi,modified)-level(Q-1,M,xi,modified))/2
    v=format(float(val.mid()),'.6f')
    assert abs(val-arb(v))<arb('0.0000006')
    return v
if __name__=='__main__':
    print("M xi Q reference modified")
    used=set()
    for M,T,F,xi,Q,*_ in plan():
        if (M,Q) in used:continue
        used.add((M,Q))
        print(M,xi,Q,centered(Q,M,xi,0),centered(Q,M,xi,1),flush=True)
