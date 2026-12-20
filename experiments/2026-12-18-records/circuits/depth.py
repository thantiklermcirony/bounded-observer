"""On second-half jobs, swap =distance left/right scheduled rows within disjoint groups.
Keep every nearer row and the central outcome fixed. This tests dependence on the schedule.
"""
from forecast import np,p1,get,write,NAMES
def test(x,y,d,draws=99999,seed=1826):
    J,K,Q=x.shape;tr=slice(0,J//2);te=slice(J//2,None)
    # fit current mean and per-setting slope from independent training jobs.
    c=x[tr,1:-1]+20*np.arange(Q);a=p1[x[tr,:-2]];z=y[tr,1:-1]
    n=np.bincount(c.ravel())
    def pool(t):return np.bincount(c.ravel(),weights=t.ravel())/n
    ma=pool(a);mz=pool(z)
    slope=pool((a-ma[c])*(z-mz[c]))/pool((a-ma[c])**2)
    centre=np.arange(d,K-d,2*d+1)
    k=x[te][:,centre,:]+20*np.arange(Q)
    r=y[te][:,centre,:]-mz[k]
    if d>1:
        r-=slope[k]*(p1[x[te][:,centre-1]]-ma[k])
    # Contrasts unchanged by any allowed sign flips except their own sign.
    L=p1[x[te][:,centre-d]];R=p1[x[te][:,centre+d]]
    trial=(slope[k]*(L-R)*r).mean(2)*1e6
    observed=trial.sum()
    rng=np.random.default_rng(seed)
    high=0
    for i in range(0,draws,1024):
        signs=2*rng.integers(2,size=(min(1024,draws-i),trial.size),dtype=np.int8)-1
        high+=np.count_nonzero(signs@trial.ravel()>=observed-1e-10)
    return dict(groups=trial.size,mean=trial.mean(),wins=int((trial.mean(1)>0).sum()),jobs=len(trial),ge=high,draws=draws,p=(high+1)/(draws+1))
def main():
    rows=[]
    for name,(x,y,q) in get().items():
        if name in NAMES:
            for d in range(1,7):
                rows.append(dict(collection=name,distance=d,**test(x,y,d)))
    print(write(rows,'depth').round(6).to_string(index=False))
if __name__=='__main__':main()
