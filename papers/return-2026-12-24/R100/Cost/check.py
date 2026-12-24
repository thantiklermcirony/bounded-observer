"""Theory only. Test invariant operations by explicit charge blocks."""
from math import sqrt
import numpy as np

h,k=45/125,36/125
D=np.hypot(h,k)
def opt(p, slope=False):
    # Homogeneous concave objective and a supporting hyperplane for positive p.
    g=np.zeros(len(p))
    t=0
    for j,a in enumerate(p):
        for l in (j-1,j+1):
            inside=0<=l<len(p)
            b=p[l] if inside else 0
            z=sqrt(a*(h*h*a+k*k*b))
            t+=z/2
            if slope:
                g[j]+=(2*h*h*a+k*k*b)/(4*z)
                if inside:g[l]+=k*k*a/(4*z)
    return (t,g) if slope else t
def blocks(p,phase=1):
    n=len(p)
    R=np.outer(np.sqrt(p),np.sqrt(p))*phase+np.diag(p)*(1-phase)
    best=simple=0
    for s in [-1,1]:
        H=np.kron(np.array([[h+s*h,s*k],[s*k,-h+s*h]])/2,R)
        for j in range(n+1):
            ix=([j] if j<n else [])+([n+j-1] if j else [])
            T=H[np.ix_(ix,ix)]
            best+=abs(np.linalg.eigvalsh(T)).sum()/2
            Q=np.array([[.8,s*.6],[s*.6,-.8]]) if len(ix)>1 else np.array([[1 if not j else -1]])
            simple+=np.trace(T@Q)/2
    return best,simple
rng=np.random.default_rng(100)
for L in [1,2,3,4,5,10,25]:
    for _ in range(100):
        p=rng.dirichlet(np.ones(L))
        u,g=opt(p,True)
        b,f=blocks(p)
        assert abs(u-b)<1e-12 and b>=f-1e-13 and abs(g@p-u)<1e-12
        if L==2:assert b<=(h+D)/2
        q=rng.dirichlet(np.ones(L))
        assert opt(q)<=g@q+1e-12
        assert abs(blocks(p,0)[0]-h)<1e-12
    p=np.ones(L)/L
    b,f=blocks(p)
    assert abs(b-((L-1)*D+h)/L)<1e-13
    print('%2d occupied levels, uniform, optimal %.9f, simple %.9f'%(L,(1+b)/2,(1+f)/2))
assert (1+blocks([.5,.5])[0])/2<.712<(1+blocks([1/3]*3)[1])/2
lo,hi=.1,.4
for _ in range(55):
    x=(lo+hi)/2
    p=np.array([x,1-2*x,x])
    u,g=opt(p,True)
    if g[0]>g[1]:lo=x
    else:hi=x
assert g.max()-u<1e-12
print('Three-level p',*[round(v,10) for v in p])
print('Optimal success, numerical tangent bracket %.12f to %.12f'%((1+u)/2,(1+g.max())/2))
print('700 random ladders checked, including dephased controls.')
