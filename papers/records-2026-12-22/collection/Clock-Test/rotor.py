"""Two O(4) rotors, finite angular cutoff on each site, all charges."""
import math
import numpy as np
from scipy.special import iv,ivp
from functools import lru_cache
from dataclasses import dataclass
def admits(l,k,p):
    return abs(l-k)<=p<=l+k and (l+k-p)%2==0
@lru_cache(None)
def top(l,k,p):
    assert admits(l,k,p)
    d=(l+k-p)//2
    vals={(l-2*j,k-2*(d-j)):(-1)**j*math.comb(d,j)/math.sqrt(math.comb(l,j)*math.comb(k,d-j))
          for j in range(d+1)}
    scale=math.sqrt(sum(z*z for z in vals.values()))
    return {mn:z/scale for mn,z in vals.items()}
def half(l,m,u,ll):
    if ll==l+1:return math.sqrt((l+2+u*m)/(2*(l+1)))
    assert ll==l-1
    return -u*math.sqrt((l-u*m)/(2*(l+1)))
@lru_cache(None)
def recouple(l,k,ll,kk,p):
    w=top(ll,kk,p)
    return sum(u*c*w.get((m+u,n-u),0.)*half(l,m,u,ll)*half(k,n,-u,kk)
               for (m,n),c in top(l,k,p).items() for u in (-1,1))
def dim(q,p,r):
    return sum(1 for m in range(-p,p+1,2) if abs(2*q-m)<=r and (2*q-m+r)%2==0)
@dataclass
class Block:
    p:int
    r:int
    labels:np.ndarray
    X:np.ndarray
    val:np.ndarray
    mat:np.ndarray
@lru_cache(None)
def blocks(N):
    out=[]
    for p in range(2*N+1):
        for r in range(p,2*N+1,2):
            pairs=[(l,k) for l in range(N+1) for k in range(N+1)
                   if admits(l,k,p) and admits(l,k,r)]
            if not pairs:continue
            X=np.zeros((len(pairs),len(pairs)))
            for i,(l,k) in enumerate(pairs):
                for j,(ll,kk) in enumerate(pairs):
                    if abs(l-ll)!=1 or abs(k-kk)!=1:continue
                    X[j,i]=.5*math.sqrt((l+1)*(k+1)/((ll+1)*(kk+1)))*recouple(l,k,ll,kk,p)*recouple(l,k,ll,kk,r)
            assert np.max(abs(X-X.T))<5.e-14
            if p==r==0:assert np.allclose(X,.5*(np.eye(N+1,k=1)+np.eye(N+1,k=-1)))
            val,mat=np.linalg.eigh(X)
            assert max(abs(val))<1
            out.append(Block(p,r,np.array(pairs),X,val,mat))
    size=sum(len(g.X)*(g.p+1)*(g.r+1)*(1+(g.p!=g.r)) for g in out)
    assert size==sum((l+1)**2 for l in range(N+1))**2
    return out
def multiplicity(g,q):
    return dim(q,g.p,g.r)*(1+(g.p!=g.r))
def temporal(N,F):
    n=np.arange(1,N+2)
    t=iv(n,F)
    f=ivp(n,F)/t
    return np.log(t/t[0]),f-f[0]
def factors(g,F,tf):
    t,f=tf
    y=(g.mat*np.exp(F*(g.val-1)))@g.mat.T
    d=np.exp(.5*t[g.labels].sum(1))
    return y*d,.5*f[g.labels].sum(1)
def matrix(g,F,tf,side):
    S,f=factors(g,F,tf)
    u,s,vh=np.linalg.svd(S)
    assert min(s)>0
    j=-2*np.log(s)
    X=u.T@g.X@u-np.eye(len(s))
    Y=(vh*f)@vh.T
    z=(j[:,None]-j[None,:])/2
    rat=np.divide(z,np.sinh(z),out=np.ones_like(z),where=z!=0)
    if side=='left':
        U=u
        deriv=-2*rat*(np.cosh(z)*X+Y)
    else:
        assert side=='right'
        U=vh.T
        deriv=-2*rat*(X+np.cosh(z)*Y)
    return j,U,deriv
def J(g,F,tf,side):
    j,U,d=matrix(g,F,tf,side)
    return (U*j)@U.T,U@d@U.T
def levels(N,F):
    tf=temporal(N,F)
    return [(g,-2*np.log(np.linalg.svd(factors(g,F,tf)[0],compute_uv=False))) for g in blocks(N)]
def partition(spec,T,q):
    return sum(multiplicity(g,q)*np.exp(-T*j).sum() for g,j in spec)
def control():
    import stretch
    from controls import square,summary
    F,h=1.6,.38
    exact=summary(*square(F,h,15,15,48))
    print('cut blocks max_block meanQ meanQ2 p0 p1 max_error')
    print('quadrature',*[f'{x:.9f}' for x in exact])
    for n in [2,3,4,5,6,7,8,10]:
        spec=levels(n,F)
        q=np.arange(-2*n,2*n+1)
        z=np.array([partition(spec,2,i) for i in q])*np.exp(2*h*q)
        val=summary(q,z/z.sum())
        error=max(abs(val-exact))
        print(n,len(spec),max(len(g.X) for g,j in spec),*[f'{x:.9f}' for x in val],f'{error:.2g}',flush=True)
    assert error<1.e-7
    for n in (3,5):
        F=2.6
        eps=1.e-5
        e=0.
        for side in ('left','right'):
            for g in blocks(n):
                j,d=J(g,F,temporal(n,F),side)
                r,l=[J(g,x,temporal(n,x),side)[0] for x in (F+eps,F-eps)]
                e=max(e,np.max(abs((r-l)/(2*eps)-d)))
        print('matrix derivative errors under threshold',n,e<3.e-7)
        assert e<3.e-7
if __name__=='__main__':control()
