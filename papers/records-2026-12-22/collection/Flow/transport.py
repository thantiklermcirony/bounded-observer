"""Compressed earlier history, its angular cutoffs and direct evolution control."""
from basis import *
from math import pi
def path(y):return 2/(y*(sqrt(R+C/y)+sqrt(R)))
Y0=1.e6
chi=path(Y)-path(Y0)
caps=[2,3,4,6,10]
def dictionary(m=6,bmax=40.,n=20):
    from history import stage,split
    j=np.arange(m)
    b=np.sqrt(.5+.5*np.cos((j+.5)*pi/m))*bmax
    states=np.array([stage(float(k),n) for k in b])
    z=np.array([split(t,k,n) for k,t in zip(b,states)])
    amps=np.column_stack([z,states[:,n+11:n+9+max(caps)]])
    tau=chi*np.sin((j+.5)*pi/(2*m))
    idx=np.array([0,1,1,1,0,0,0]+[i%2 for i in range(3,max(caps)+1)])
    coeff=np.empty_like(amps)
    U=b[:,None]*tau
    amps[:,0]-=1
    coeff[:,idx==0]=np.linalg.solve(np.cos(U)-1,amps[:,idx==0])
    coeff[:,idx==1]=np.linalg.solve(np.sin(U),amps[:,idx==1])
    return tau,coeff,idx
def compact(b,rep):
    tau,coeff,idx=rep
    q=b[:,None]*tau
    z=(np.cos(q)-1)@(coeff*(1-idx))+np.sin(q)@(coeff*idx)
    z[:,0]+=1
    return z
def init(b,n,z,cap):
    t=prepare(b,n,z[:7])
    t[n+11:n+9+cap]=z[7:5+cap]
    return t
def task(args):
    b,z,cutoffs,n,tol,grid=args
    val=[]
    for cap in cutoffs:
        original=sources.seed
        try:
            sources.seed=lambda start,b,n: init(b,n,z,cap)
            val.append(sources.single(b,Y,n,tol,grid))
        finally:
            sources.seed=original
    val.append(sources.single(b,Y0,n,tol,grid))
    return np.stack(val,axis=1)
def earlier(bs,n=28,tol=2.e-7,grid=grid0,cutoffs=caps):
    z=compact(bs,dictionary())
    with ProcessPoolExecutor(max_workers=5) as pool:
        return np.stack(list(pool.map(task,[(b,row,cutoffs,n,tol,grid) for b,row in zip(bs,z)])))
if __name__=='__main__':
    bs=np.linspace(.4,40.,397)
    src=earlier(bs)
    print(src.shape)
    if len(sys.argv)==2:np.savez(sys.argv[1],bs=bs,src=src)
