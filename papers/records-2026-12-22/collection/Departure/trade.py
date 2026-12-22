"""Offer the late start the same freedom in each channel, then require a shared input."""
from certificate import *
from itertools import combinations
def fit(p,jj):
    a=(p/s)[:,jj].reshape(len(p),-1).T
    b=(y/s)[jj].ravel()
    one=-np.ones(len(b))
    res=linprog(np.r_[np.zeros(len(p)),1],
            A_ub=np.vstack([np.column_stack([a,one]),np.column_stack([-a,one])]),
            b_ub=np.r_[b,-b],bounds=[(0,10)]*len(p)+[(0,None)])
    assert res.success
    x=res.x[:-1]
    assert min(x)>-1.e-8 and max(x)<10+1.e-8
    model=np.tensordot(x,p,axes=1)
    worst=abs((model-y)/s).max(axis=1)
    assert abs(max(worst[jj])-res.fun)<1.e-5
    return worst,model
def audit(p):
    print('Y channels minimized_max maxTT maxTE maxEE')
    for st in [0,1]:
        for size in (1,2,3):
            for jj in combinations(range(3),size):
                ids=list(jj)
                worst,_=fit(p[:,st],ids)
                print(starts0[st],'+'.join(tags[k] for k in ids),
                      ' '.join('%.5f'%v for v in [max(worst[ids]),*worst]))
                if size==1:assert worst[ids[0]]<1.e-5
                if size==3 and st==0:assert worst.max()>3
if __name__=='__main__':
    bs=np.linspace(.4,40.,397)
    z=build(bs,starts0[:2],28,2.e-7,grid0)
    n,p=project(bs,z,grid0)
    audit(p)
