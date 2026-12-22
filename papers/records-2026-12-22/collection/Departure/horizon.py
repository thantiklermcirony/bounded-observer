"""Primary, unlensed TT, TE, EE band diagnostics. No transfer functions from CAMB."""
from sources import *
from radial import rays
lo,hi=90,989
L=np.arange(lo,hi+1)
mult=L*(L+1.)
tags=['TT','TE','EE']
groups=len(L)//30
def binning(a):
    return (a*mult).reshape((*a.shape[:-1],groups,30)).sum(axis=-1)/mult.reshape(-1,30).sum(axis=-1)
centers=binning(L)
def measured():
    data=np.stack([np.loadtxt(Path(__file__).with_name('sky_'+t+'.txt'))[lo//30-1:hi//30] for t in tags])
    assert np.max(abs(data[:,:,0]-centers))<1.e-5
    return data[:,:,1],data[:,:,2]
def blocks(bs,z,grid,stride=64):
    interpS=CubicSpline(bs,z,axis=0)
    dist=mesh(*grid)[1]
    ns=np.arange(ceil(bs[0]/sqrt(W))+stride//2-1,int(bs[-1]/sqrt(W)),stride,dtype=np.int64)
    for i in range(0,len(ns),128):
        n=ns[i:i+128]
        b=np.sqrt(W*n*(n+2))
        assert min(b)>=bs[0] and max(b)<=bs[-1]
        tf=rays(n,W,dist,interpS(b),lo,hi)
        v=2*(2.72548e6)**2*AS*(b/(.05*RD))**(NS-1)*stride/(n+1)
        t,e=tf[:,:,:,0],tf[:,:,:,1]
        a=np.stack([t*t,t*e,e*e],axis=2)*v[:,None,None,None]*mult
        yield n,binning(a)
def project(bs,z,grid,stride=64):
    rows=list(blocks(bs,z,grid,stride))
    return np.concatenate([r[0] for r in rows]),np.concatenate([r[1] for r in rows])

starts0=(10600,21200,42400,84800,169600,1000000)
grid0=(180,6,.15)
grid1=(120,8,.125)
def compute(refined=False):
    if refined:
        bs=np.linspace(.4,45.,447)
        grid=grid1
        z=build(bs,[10600,1000000],36,1.e-7,grid)
    else:
        bs=np.linspace(.4,40.,397)
        grid=grid0
        z=build(bs,starts0,28,2.e-7,grid)
    return bs,z,grid
def table(p,starts=starts0):
    import sys
    print('# Y ell TT TE EE in uK^2')
    for start,triple in zip(starts,p.sum(axis=0)):
        np.savetxt(sys.stdout,np.column_stack([np.full(len(centers),start),centers,triple.T]),fmt='%d %.6f %.7g %.7g %.7g')
if __name__=='__main__':
    n,p=project(*compute())
    table(p)
