"""Local subdivision, static response, paired determinants and a wave counterexample."""
from web import np, grid, scattered, refine, webs, stiffness
from packing import angles
from shares import center


def costs(p,t,u):
    P,D = webs(p,t)
    K,c,rho = angles(t,u,P)
    G,lp,L,_ = stiffness(P,c)
    Gd,ld,_,_ = stiffness(D,1/c)
    logratio = .5*(ld+np.log(c).sum()-lp)
    assert abs(np.linalg.det(G)-np.exp(2*logratio))<1e-10
    assert np.max(abs(Gd*np.linalg.det(G)-G))<1e-10
    Q = int(np.sum((6-np.bincount(t.ravel()))**2))
    return K,G,L.toarray(),logratio,Q,c


def split(p,t,u):
    # One neutral insertion at the first face. Boundary nodes and all old readings stay fixed.
    n = len(p)
    K,G,L,w,Q,c = costs(p,t,u)
    mid = refine(p,t)[0][n]
    i,j,k = t[0]
    s = np.vstack([t[1:],[[i,j,n],[j,k,n],[k,i,n]]])
    d0 = center(np.exp(u[t[0]]))
    v = np.r_[u,np.log(d0)]
    q = np.vstack([p,mid])
    K1,G1,L1,w1,Q1,c1 = costs(q,s,v)
    reduced = L1[:-1,:-1]-np.outer(L1[-1,:-1],L1[-1,:-1])/L1[-1,-1]
    gap = np.max(abs(reduced-L))
    assert gap<1e-12 and np.max(abs(K1-np.r_[K,0]))<1e-12
    assert abs(w1-w)<1e-11 and np.max(abs(G1-G))<1e-11
    delta = 12-2*sum(6-np.bincount(t.ravel())[t[0]])
    assert Q1-Q==delta
    print('vertices %d->%d, Q %d->%d, log ratio %.8f->%.8f, full response error below 1e-12'%(
          n,n+1,Q,Q1,0 if abs(w)<1e-12 else w,0 if abs(w1)<1e-12 else w1))
    return q,s,v


def compensated():
    # Two alternating classes of inserted sites on an otherwise regular torus.
    from math import sqrt
    def g(d):
        return sqrt(d/(2+d))*(1+4/(3*(1+d)))
    a = .08
    target = 2/sqrt(3)-g(a)
    lo,hi=.16,1.
    assert g(lo)<target<g(hi)
    for _ in range(60):
        mid=(lo+hi)/2
        if g(mid)<target:
            lo=mid
        else:
            hi=mid
    p,t=grid(4)
    K,G,L,w,Q,c = costs(p,t,np.zeros(len(p)))
    p1,t1=refine(p,t)
    radii = np.where(np.arange(len(t))%2==0,a,mid)
    K1,G1,L1,w1,Q1,c1=costs(p1,t1,np.r_[np.zeros(len(p)),np.log(radii)])
    n=len(p)
    red = L1[:n,:n]-L1[:n,n:]@np.linalg.solve(L1[n:,n:],L1[n:,:n])
    assert .909<max(abs(K1))<.911 and np.max(abs(G-G1))<1e-12 and np.max(abs(red-L))<1e-12
    print('alternating radii %.9f %.9f, max deficit %.7f, d %.9f, reduced response identical'%(
        a,mid,max(abs(K1)),np.linalg.det(G1)))


if __name__=='__main__':
    p,t=grid(5)
    q,s,v=split(p,t,np.zeros(len(p)))
    # Next, split one of the just-created faces.
    split(q,np.roll(s,1,axis=0),v)
    p,t=scattered(64,117)
    split(p,t,np.random.default_rng(22).normal(size=len(p)))
    compensated()
