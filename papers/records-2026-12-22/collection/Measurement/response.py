"""Extract a finite change under uniform dilation. All modeled trace curves are predictions."""
from pathlib import Path
import numpy as np
from scipy.optimize import root
from scipy.special import digamma,loggamma
from functools import lru_cache
import dilate,large,retune
from simulate import plan
from analyze import read,stats,results
@lru_cache(maxsize=500)
def solve(N,L,alt):
    g=np.arange(N)-(N-1)/2
    b=np.sinh(np.pi)
    def residual(x):
        d=x[:,None]-x[None,:]
        z=1j*d/(2*np.pi)
        f=4*(loggamma(1+z)-loggamma(.5+z)).imag
        if alt:f+=8*np.arctan(np.sinh(d)/b)
        return L*np.sinh(x)+f.sum(1)-2*np.pi*g
    def jac(x):
        d=x[:,None]-x[None,:]
        z=1j*d/(2*np.pi)
        f=(2/np.pi)*(digamma(1+z)-digamma(.5+z)).real
        if alt:f+=8*b*np.cosh(d)/(b*b+np.sinh(d)**2)
        return np.diag(L*np.cosh(x)+f.sum(1))-f
    x=root(residual,np.arcsinh(2*np.pi*g/L),jac=jac,options={'xtol':1.e-11}).x
    for _ in range(2):
        x-=np.linalg.solve(jac(x),residual(x))
    assert np.max(abs(residual(x)))<1.e-8 and np.all(np.diff(x)>0)
    s=np.sinh(x)
    e=np.cosh(x).sum()
    return np.array([e,e-L*s@np.linalg.solve(jac(x),s)])
def slope(q,L,alt):
    return (solve(q+1,L,alt)-solve(q-1,L,alt))/2
def twice(q,L,alt):
    return 2*slope(q,2*L,alt)[0]-slope(q,L,alt)[0]
def curves():
    L=377/47.07
    print("Q local_ref local_alt mean_ref mean_alt")
    last=None
    for q in [*range(2,68,2),80,96,112,128]:
        x,y=[slope(q,L,k)[1] for k in (0,1)]
        a,b=[twice(q,L,k) for k in (0,1)]
        if last is not None:
            if x>y and last[0]<last[1]:print("local crossing before",q)
            if a>b and last[2]<last[3]:print("mean crossing before",q)
        last=(x,y,a,b)
        if q in (16,30,32,60,128) or abs(a-b)<.04:print(q,*[f"{v:.6f}" for v in last])
        if q in (16,60,128):
            for k in (0,1):
                h=1.e-5
                fd=sum(sign*(1+sign*h)*slope(q,(1+sign*h)*L,k)[0] for sign in (-1,1))/(2*h)
                assert abs(fd-last[k])<1.e-6
def table():
    small={(m,t,q):s for m,t,q,*s in list(results())[:12]}
    for file,schedule in [('dilate',dilate.tasks()),('large',large.tasks()),('retune',retune.tasks())]:
        rows=read(file+'.txt',schedule)
        for i in range(0,len(rows),6):
            g=rows[i:i+6]
            m,t,f,xi,q,bias,*_=g[0][0]
            x=small[m//2,t//2,q]
            z=stats(g)
            L=m/(2*xi)
            for k in (0,1): assert abs(slope(q,L,k)[0]-x[k-2])<1.e-6
            y=2*z[0]-x[0]
            e=np.hypot(2*z[1],x[1])
            a,b=[twice(q,L,k) for k in (0,1)]
            yield [m//2,q,x[0],z[0],z[1],y,e,a,b,*(2*z[j]-x[j] for j in (4,5,6,7)),z[8]]
def main():
    curves()
    print("sites Q cost doubled se_doubled response se ref alt first second start0 start1 min_side_doubled")
    for r in table():
        print(*r[:2],*[f"{v:.6f}" for v in r[2:-1]],r[-1],flush=True)
if __name__=="__main__":main()
