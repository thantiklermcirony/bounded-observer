"""Exact-law finite examples in floating point. Only the cutoff estimate is analytic."""
from math import sqrt, ceil, pi, sinh, exp, erfc
from itertools import product
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad
from supply import configurations, tiny_chain

h=.125
def nu(d):
    def integrand(k):
        u=2*h*np.sin(k)
        return u*(u*u/(d*d+u*u)) / (2*pi)
    return quad(integrand,0,pi,epsabs=1e-12)[0]

def law(W,p,q,x,D):
    m=len(W)//2
    coords=np.arange(-m,m+1)
    occ=np.where(coords<=0,float(p),float(q))
    occ[m+x]=1.
    first=coords>=x
    W1=W[m+D:,:]*np.sqrt(occ)[None,:]
    C=W1.conj().T@W1
    C.flat[::len(C)+1]+=first*(1-occ)
    v=np.linalg.eigvalsh(C)
    assert v.min()>-2e-10 and v.max()<1+2e-10
    probs=np.array([1.])
    for t in np.clip(v,0.,1.):
        probs=np.convolve(probs,[1-t,t])
    return first.sum(),probs

def compare():
    n=0
    m=3
    for d,t in [(0.,16.),(.125,8.),(.875,23.)]:
        W=tiny_chain(m,d,t)
        occ,table=configurations(W)
        for p,q,x,D in product((.25,.65,1.),(0.,.25,.5),(-3,-1,0),(1,2)):
            occp=np.where(np.arange(2*m+1)<=m,p,q)
            occp[m+x]=1.
            mass=np.where(occ,occp,1-occp).prod(axis=1)
            k,probs=law(W,p,q,x,D)
            w=mass[:,None]*table
            loc=k+occ[:,m+D:].sum(1)[None,:]-occ[:,m+x:].sum(1)[:,None]
            assert np.all(w[loc>=len(probs)]==0)  # different total particle numbers
            true=np.bincount(loc[w>0],weights=w[w>0],minlength=len(probs))
            assert np.max(abs(true-probs))<1e-10
            n+=1
    print(n,'excess distributions against direct seven-position enumeration')

def normal(x):
    return erfc(-x/sqrt(2))/2

def check():
    delta=.125
    A=.75*nu(delta)
    B=nu(1-delta)
    r=.5
    w=r*(1-r)
    gap=sqrt(A)-sqrt(B)
    print('A=%.9f B=%.9f geom=%.9f rate=%.9f'%(A,B,sqrt(A*B),gap*gap/(4*w)))
    print('kappa     5 optimal error %.7f'%normal(-5*gap/sqrt(2*w)))
    print('U     contrast  b    low miss  high miss    low CLT   high CLT    cutoff TV cap')
    for U in (160,320,640,1280,2560):
        kappa=5.
        contrast=kappa/sqrt(U)
        p,q=r+contrast/2,r-contrast/2
        D=1
        b=max(D,round(kappa*sqrt(A*B)*sqrt(U)/r))
        x=D-b
        m=ceil(.34*U)+36
        assert -m<=x
        cap=4*h*h*U*U*exp(-(m-D)+2*h*U*sinh(1))
        vals=[]
        for d,t in [(delta,.75*U),(1-delta,U)]:
            main=np.zeros(2*m+1)
            main[m]=d
            a,v=eigh_tridiagonal(main,h*np.ones(2*m),lapack_driver='auto')
            W=(v*np.exp(-1j*t*a))@v.T
            k,prob=law(W,p,q,x,D)
            vals.append(sum(prob[:k]) if d==delta else sum(prob[k:]))
        z=r*b/sqrt(U)
        low=normal((z-kappa*A)/sqrt(2*w*A))
        high=normal((kappa*B-z)/sqrt(2*w*B))
        print('%4d %.8f %3d  %.7f  %.7f  %.7f  %.7f    %.2g'%(U,contrast,b,*vals,low,high,cap))

if __name__=='__main__':
    compare()
    check()
