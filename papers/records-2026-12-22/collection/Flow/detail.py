"""Finer angular scales held out of the fits. Primary band powers through l=1979."""
from parameters import *
from transport import caps
maxl=1979
ells=np.arange(lo,maxl+1)
m=ells*(ells+1.)
def binall(a):
    return (a*m).reshape((*a.shape[:-1],-1,30)).sum(axis=-1)/m.reshape(-1,30).sum(axis=-1)
centres=binall(ells)
observed=np.stack([np.loadtxt(here.parent/'Departure'/('sky_'+t+'.txt'))[lo//30-1:maxl//30] for t in tags])
assert abs(observed[:,:,0]-centres).max()<1.e-5
Ydata,Err=observed[:,:,1],observed[:,:,2]
def projection(bs,src,tr,grid=grid0,stride=64):
    dist=mesh(*grid)[1]
    spline=CubicSpline(bs,np.concatenate([src,tr],axis=2),axis=0)
    ns=np.arange(ceil(bs[0]/sqrt(W))+stride//2-1,int(bs[-1]/sqrt(W)),stride,dtype=np.int64)
    allp=[]
    for i in range(0,len(ns),32):
        n=ns[i:i+32]
        b=frequencies(n)
        t=rays(n,W,dist,spline(b),lo,maxl)
        # Apply each fixed vector of signed amplitudes to T and E BEFORE squaring.
        z=states(b)
        model=np.matmul(z,t[:,:7].reshape(len(b),7,-1)).reshape(len(b),z.shape[1],len(ells),2)
        tf=np.concatenate([model,t[:,7:]],axis=1)
        v=2*(2.72548e6)**2*AS*(b/(.05*RD))**(NS-1)*stride/(n+1)
        T,E=tf[:,:,:,0],tf[:,:,:,1]
        a=np.stack([T*T,T*E,E*E],axis=2)*v[:,None,None,None]*m
        allp.append(binall(a).sum(axis=0))
    return np.sum(allp,axis=0)
names=['rest']+[c[0] for c in cases]+['nu'+str(c) for c in caps]+['early']
def table(a):
    assert len(names)==len(a)
    print('# index ell TT TE EE  order:',' '.join(names))
    for i,r in enumerate(a):
        np.savetxt(sys.stdout,np.column_stack([np.full(len(centres),i),centres,r.T]),fmt='%d %.6f %.9g %.9g %.9g')
if __name__=='__main__':
    from transport import earlier
    bs=np.linspace(.4,40.,397)
    src=collect(bs)
    tr=earlier(bs)
    table(projection(bs,src,tr))
