"""Independent ODE solves for the recipes plus an extension above the fitted cutoff."""
from refit import fresh
from detail import *
from transport import compact,dictionary,init
def job_check(args):
    b,n,tol,grid,prior=args
    val=[one(b,c,n,tol,grid) for c in fresh(np.array([b]))[0]]
    if b<=40.00001:
        original=sources.seed
        try:
            sources.seed=lambda start,b,n: init(b,n,prior,10)
            val.append(sources.single(b,Y,n,tol,grid))
        finally:
            sources.seed=original
    else:
        val.append(np.zeros_like(val[0]))
    val.append(sources.single(b,1.e6,n,tol,grid))
    return np.stack(val,axis=1)
def check_sources(bs,n=32,tol=1.e-7,grid=grid1):
    prior=compact(bs,dictionary())
    with ProcessPoolExecutor(max_workers=5) as pool:
        return np.stack(list(pool.map(job_check,[(b,n,tol,grid,row) for b,row in zip(bs,prior)])))
def fine_sources():
    # Extend without changing the low-frequency models. Anchor 40 shared.
    x=np.linspace(.4,40.,397)
    yb=np.linspace(40.,80.,401)
    return x,check_sources(x),yb,check_sources(yb,grid=grid2)
grid2=(180,8,.085)
def direct(bs,z,grid,stride=48):
    dist=mesh(*grid)[1]
    S=CubicSpline(bs,z,axis=0)
    ns=np.arange(ceil(bs[0]/sqrt(W))+stride//2-1,int(bs[-1]/sqrt(W)),stride,dtype=np.int64)
    a=[]
    for j in range(0,len(ns),48):
        n=ns[j:j+48]
        b=frequencies(n)
        tf=rays(n,W,dist,S(b),lo,maxl)
        T,E=tf[...,0],tf[...,1]
        v=2*(2.72548e6)**2*AS*(b/(.05*RD))**(NS-1)*stride/(n+1)
        a.append(binall(np.stack([T*T,T*E,E*E],axis=2)*m*v[:,None,None,None]).sum(axis=0))
    return np.sum(a,axis=0)
def diagnostics(low,tail):
    U,L=np.loadtxt(here/'control.txt')[:,1:].T.reshape(2,3,-1)
    print('label D_low max_low D_extended max_extended extra_TT_max extra_TE_max extra_EE_max')
    for j,name in enumerate(['rest4','move4','joint3','nu10','early']):
        r=(low[j]-U)/Err
        a=np.array([np.linalg.norm(r),np.max(abs(r))])
        if j==3:
            print(name,'%.5g %.5g'%tuple(a),'not extrapolated')
            continue
        d=tail[j]/Err
        print(name,' '.join('%.5g'%t for t in (*a,np.linalg.norm(r+d),np.max(abs(r+d)),*abs(d).max(axis=1))))
    print('nu10 vs early low max','%.6g'%abs((low[3]-low[4])/Err).max())
if __name__=='__main__':
    x,z,yb,tz=fine_sources()
    diagnostics(direct(x,z,grid1),direct(yb,tz,grid2))
