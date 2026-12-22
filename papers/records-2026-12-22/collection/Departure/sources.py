"""Recombination sources. The only imported plasma history is the opacity."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
from evolve import *
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor
@lru_cache(None)
def mesh(end,degree,step):
    t=np.linspace(0.,log(2100.),100001)
    y=np.exp(t)
    H=np.sqrt(A/y**2+C*y+R*y**2)
    q=np.array([interp(opacity,h) for h in t])
    def panel(y):return 2/(y*(sqrt(R+C/y)+sqrt(R)))
    a,f=panel(2000),panel(end)
    edges=np.linspace(a,f,ceil((f-a)/step)+1)
    u,v=np.polynomial.legendre.leggauss(degree)
    h=(edges[1]-edges[0])/2
    s=(edges[:-1,None]+h*(u+1)).ravel()
    x=np.log(s*(sqrt(R)+C*s/4))
    def total(integrand):
        return CubicSpline(t,cumulative_simpson(integrand/H,x=t,initial=0))(-x)
    dist=total(np.ones_like(t))
    tau=total(q)
    y=np.exp(-x)
    L=np.sqrt(C*y+R*y**2)
    HH=np.sqrt(L**2+A/y**2)
    weight=np.tile(h*v,len(edges)-1)*L/HH*np.exp(-tau)
    rate=np.array([interp(opacity,-j) for j in x])
    assert tau[0]>25 and abs(weight@rate-0.945)<.008,(tau[0],weight@rate)
    return x,dist,HH,weight,rate
@njit
def derivatives(x,state,b,w,d,e,op):
    out=np.empty_like(state)
    for i in range(len(x)):
        out[i]=rhs(x[i],state[i],b,w,d,e,op,True)
    return out
def single(b,start,n,tol,grid,w=W):
    x,dist,H,weight,q=mesh(*grid)
    d,e=matrix(b,w,n)
    state=seed(start,b,n)
    args=b,w,d,e,opacity,True
    out=[]
    for a,f,method in [(start,1500.,'LSODA'),(1500.,grid[0],'DOP853')]:
        points=x[(x>=-log(a))&(x<-log(f))]
        sol=solve_ivp(rhs,(-log(a),-log(f)),state,method=method,args=args,
                      t_eval=np.append(points,-log(f)),rtol=tol,atol=tol*1.e-3)
        assert sol.success
        out.append(sol.y[:,:-1].T)
        state=sol.y[:,-1]
    s=np.ascontiguousarray(np.vstack(out))
    dt=derivatives(x,s,b,w,d,e,opacity)*H[:,None]
    g,m,p=7,8+n,9+2*n
    y=np.exp(-x)
    a=1.6*y*y*(1.-3.*w/(b*b))/(d[1]*d[2])
    Q=G*s[:,g+2]+N*s[:,m+2]
    F=s[:,0]-a*Q
    fp=dt[:,0]-a*(G*dt[:,g+2]+N*dt[:,m+2]-2.*H*Q)
    qp=q*(s[:,g+2]-sqrt(6.)*s[:,p+2])*.1
    return weight[:,None]*np.column_stack([dt[:,0]+fp+q*(s[:,g]+F),q*s[:,4]/sqrt(3.),
                    qp+3.*d[1]*d[2]/b**2*s[:,6],sqrt(6.)*qp])
def job(args):
    b,starts,n,tol,grid=args
    return np.stack([single(b,i,n,tol,grid) for i in starts],axis=1)
def build(bgrid,starts,n,tol,grid,workers=5):
    with ProcessPoolExecutor(max_workers=workers) as pool:
        return np.stack(list(pool.map(job,[(b,starts,n,tol,grid) for b in bgrid])))
