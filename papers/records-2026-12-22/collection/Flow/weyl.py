"""Late Weyl potentials in the same scalar model. Positive y increases into the past."""
from basis import *
from transport import compact,dictionary,init
from numba import njit
# columns: seven initial basis states, actual early solution, compressed through order 10 (through b=40)
def frequency_mesh():
    return np.r_[np.arange(1,41)*.05,np.arange(11,201)*.2,np.arange(81,161)*.5]
X=np.linspace(-log(1100.),0.,151)
@njit
def record(x,b,state,n,d):
    y=exp(-x)
    H=sqrt(A/y**2+C*y+R*y**2)
    slip=1.6*y*y*(G*state[9]+N*state[n+10])/(d[1]*d[2])
    return state[0]-state[5]-3.*H*state[6]/b**2-.5*slip
@njit
def late(x,b,state,n,d,e,op,w,step):
    out=np.empty(len(x))
    for j in range(len(x)):
        if j==0:
            out[j]=record(x[j],b,state,n,d)
            continue
        t=x[j-1]
        while t<x[j]:
            y=exp(-t)
            H=sqrt(A/y**2+C*y+R*y**2)
            q=interp(op,-t)
            dt=min(x[j]-t,.025,step*H/(b+q*(1.+4.*G*y/(3.*B))))
            k1=rhs(t,state,b,w,d,e,op,True)
            k2=rhs(t+dt*.5,state+.5*dt*k1,b,w,d,e,op,True)
            k3=rhs(t+dt*.5,state+.5*dt*k2,b,w,d,e,op,True)
            k4=rhs(t+dt,state+dt*k3,b,w,d,e,op,True)
            state=state+(dt/6.)*(k1+2*k2+2*k3+k4)
            t+=dt
        out[j]=record(t,b,state,n,d)
    return out,state
def solve_mode(b,st,n,begin,step=.55,tol=1.e-7):
    d,e=matrix(b,W,n)
    args=b,W,d,e,opacity,True
    sol=solve_ivp(rhs,(-log(begin),X[0]),st,method='LSODA',args=args,rtol=tol,atol=tol*1.e-3)
    assert sol.success
    out,t=late(X,b,sol.y[:,-1].copy(),n,d,e,opacity,W,step)
    return out,check(1.,b,n,t)
def column(args):
    b,z,n,step,tol=args
    seq=[prepare(b,n,v) for v in np.eye(7)]
    seq+=[seed(1.e6,b,n),init(b,n,z,10) if b<=40.0001 else np.zeros_like(seq[0])]
    values=[]
    for j,st in enumerate(seq):
        p,c=solve_mode(b,st,n,1.e6 if j==7 else Y,step,tol)
        assert np.all(np.isfinite(p))
        values.append(np.r_[p,c[:5]])
    return np.stack(values)
def run(bs,n=24,step=.55,tol=1.e-7):
    zs=compact(bs,dictionary())
    with ProcessPoolExecutor(max_workers=5) as pool:
        return np.stack(list(pool.map(column,[(b,z,n,step,tol) for b,z in zip(bs,zs)])))
if __name__=='__main__':
    bs=frequency_mesh()
    q=run(bs)
    print(q.shape,abs(q[:,:,-1]).max())
    if len(sys.argv)==2:np.savez(sys.argv[1],b=bs,q=q)
