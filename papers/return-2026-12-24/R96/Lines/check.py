"""Independently scaled angular spectra to mass ratios to internal response."""
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import brentq
from numpy.polynomial.legendre import legvander
from math import fsum
mu,w=roots_legendre(192)
upper=96
V=legvander(mu,upper)[:,2:].T
orders=np.arange(2,upper+1)
conv=2*(2*orders+1)/((orders-1)*orders*(orders+1)*(orders+2))
def source(m,c,d):
    k=np.sqrt((1+c+(1-c)*d*d)/2)
    S=(1-m*m)/(1+np.sqrt(1-(1-k*k)*(1-m*m)))
    return (1+d)*S/2,(1-d)*S/2
def measure(x,y,m):
    S=x+y;z=1-S;q=np.sqrt((z-m)*(z+m))
    c=1-((S-(1-m))+(1-m)**2/2)/(x*y)
    assert -1<c<1 and 0<q<z
    a=-(x+y*c)/q;b=-(y+x*c)/q
    p,r,s=legvander([c,a,b],upper)[:,2:]
    rec=V@(m**4*w/(2*(z-q*mu)**3))
    return conv*(x*x+y*y+rec**2+2*(x*y*p+rec*(x*r+y*s)))
def f2_over_v(v):
    if v<.92:
        return fsum(12*v**(2*j-1)/((2*j-1)*(2*j+1)*(2*j+3)) for j in range(1,220))
    if v==1: return 1.
    return (5*v*v-3+3*(1-v*v)**2*np.arctanh(v)/v)/(2*v**3)

def recover(data):
    b=data/conv
    b=b/np.mean(b)
    l=np.arange(60,95)
    W=((l+1)*b[l-1]+l*b[l-3])/(2*l+1)
    c,h=np.linalg.lstsq(np.column_stack([b[l-2],np.ones(len(l))]),W,rcond=None)[0]
    if not 0<c<1:raise ValueError("outside single-line class")
    C=h/(1-c)
    p=legvander([c],upper)[0,l]
    B=np.dot(b[l-2]-C,p)/np.dot(p,p)
    if not 0<B<C: raise ValueError("inconsistent photon weights")
    d=np.sqrt((C-B)/(C+B))
    x=(1+d)/2;y=1-x
    k=np.sqrt(1-2*x*y*(1-c))
    P=lambda t:(3*t*t-1)/2
    T=x*P((x+y*c)/k)+y*P((y+x*c)/k)
    Z=(b[0]-C-B*P(c))/(C+B)
    assert T>0
    if Z<=0:raise ValueError("inconsistent low multipole")
    u=Z/(np.sqrt(T*T+Z)+T)
    v=brentq(lambda v:k*f2_over_v(v)-u,0,1,xtol=1e-15)
    z=k/(v+k); S=1-z
    return z*np.sqrt(1-v*v),S*x,S*y

def test():
    rng=np.random.default_rng(9671)
    for xi,r in [(np.array([1672,1648,1656,1632]),1.5),(np.array([2172,2064,2148,2040]),4.5)]:
        errs=[]
        for _ in range(100):
            delta=rng.uniform(7,40)
            ground=rng.uniform(50,130)
            om=np.sqrt(delta**2+4*xi)
            q=[(om[0]+s*t)/2 for s in [-1,1] for t in om[1:3]]
            rho=rng.permutation(ground/(ground+np.array(q)))
            spectra=[]
            for m in rho:
                x,y=source(m,rng.uniform(.08,.75),rng.uniform(.1,.55))
                spectra.append(10**rng.uniform(-2,2)*measure(x,y,m))
            vals=[]
            for eps in [0.,1e-6,1e-4,1e-3]:
                try:
                    est=[recover(t*(1+eps*rng.normal(size=len(t))))[0] for t in spectra]
                    u,v,a,b=sorted(1/z-1 for z in est)
                    vals.append(abs(v*a/(u*b)-r))
                except ValueError:
                    vals.append(np.inf)
            errs.append(vals)
        print('target',r,'100 four-spectrum trials, median error and passes at 0.01')
        for i,e in enumerate(np.asarray(errs).T):
            print('relative noise',('0','1e-6','1e-4','1e-3')[i],'%.2g'%np.median(e) if i else 'below 1e-5',sum(e<.01))
            if i==0: assert max(e)<1e-5
if __name__=='__main__':test()
