"""Secondary analysis of the nine published particle records. See Particle-plan.md."""
import sys,hashlib
from pathlib import Path
import numpy as np
import h5py
here=Path(__file__).resolve().parent
folder=Path(sys.argv[1])
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(here/'Particle-plan.md')=='b302a803a0ec6a2263767cadb3d5385b99dc8c061b0cf544dcaad43f6010d257'
lines=(here/'particle-files.txt').read_text().splitlines()
assert len(lines)==9
raw=[]
for line in lines:
    h,f=line.split('  ')
    path=folder/f
    assert sha(path)==h
    with h5py.File(path) as df:
        assert df['pos'].shape==(3,360000)
        x=df['pos'][0,:].astype(float)
    assert np.all(np.isfinite(x))
    raw.append((x-x.mean())*16)
def rows(x,offset=0):
    t=np.arange(20000+offset,len(x)-100,100)
    return np.column_stack([x[t+100],x[t],x[t-100],x[t-20000]])
def regress(data):
    y,x,u,v=data.T
    present=x/100
    base=np.column_stack([np.ones_like(x),present])
    cub=np.column_stack([base,present**2,present**3])
    return [base,np.column_stack([base,u/100]),np.column_stack([base,v/100]),
        cub,np.column_stack([cub,u/100]),np.column_stack([cub,u>70]),np.column_stack([cub,v/100])]
def folds(rows_):
    sse=[]
    for j,test in enumerate(rows_):
        training=np.vstack([r for i,r in enumerate(rows_) if i!=j])
        losses=[]
        for a,b in zip(regress(training),regress(test)):
            coef=np.linalg.lstsq(a,training[:,0],rcond=None)[0]
            losses.append(np.sum((test[:,0]-b@coef)**2))
        sse.append(losses)
    return np.array(sse)
def gains(s):
    return 100*(1-s[[1,2,4,5,6]]/s[[0,0,3,3,3]])
def match(row,col):
    level=np.floor(row[:,1]).astype(int)
    out=np.zeros(3)
    for k in np.unique(level):
        group=row[level==k]
        up=group[:,col]>70
        w=min(up.sum(),(~up).sum())
        if w:
            diff=group[up,:2].mean(axis=0)-group[~up,:2].mean(axis=0)
            out+=w*np.array([1,*diff])
    return out
def fmt(x):return ' '.join(f'{v:.5f}' for v in x)
primary=[rows(x) for x in raw]
loss=folds(primary)
n=sum(map(len,primary))
print('records frames usable',len(raw),sum(map(len,raw)),n)
print('Percent squared-error reduction vs present, held-out recording')
print('linear 1s, linear 200s, cubic 1s, cubic 1s binary, cubic 200s')
for i,s in enumerate(loss):print(i+1,len(primary[i]),fmt(gains(s)))
print('pooled',fmt(gains(loss.sum(axis=0))))
print('positive counts',(np.array([gains(s) for s in loss])>0).sum(axis=0))
print('RMSE nm linear base, near, far, cubic base, near, binary, far')
print(fmt(np.sqrt(loss.sum(axis=0)/n)))
print('Differences previous high minus low. Weight, future nm, current nm, sign count (future>0)')
for j in [2,3]:
    vals=np.array([match(r,j) for r in primary])
    w,d,c=vals.sum(axis=0)
    print([1,200][j-2],int(w),fmt([d/w,c/w]),int((vals[:,1]>0).sum()))
