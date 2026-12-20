"""Paired probabilities and p for a specified schedule score, all exploratory."""
from common import *
from geometry import score,corr
out=Path(__file__).resolve().parent
def whole_job(x,y):
    # Count per job, per target, per history class. Random sets get the same weights for all variants.
    J=len(x);rng=np.random.default_rng(184221)
    draws=100000
    weights=rng.multinomial(J,np.full(J,1/J),size=draws)
    variants={'unadjusted':np.zeros_like(p),'bit':hi,'ties_high':(p>=.5)*1.,'six':p,'labels':np.arange(20)}
    results={};rows=[]
    for method,labels in variants.items():
        u,code,n=np.unique(labels,return_inverse=True,return_counts=True)
        g=len(u);prob=n/20
        idx=(20*np.arange(J)[:,None]+x)*g+np.roll(code[x],1,axis=1)
        counts=np.bincount(idx.ravel(),minlength=J*20*g).reshape(J,-1).astype(float)
        totals=np.bincount(idx.ravel(),y.ravel(),minlength=J*20*g).reshape(J,-1)
        def go(w):
            nn=w@counts;good=(nn>0).all(axis=1)
            v=np.full(len(w),np.nan)
            v[good]=W(((w[good]@totals)/nn[good]).reshape(-1,20,g)@prob)
            return v
        sim=np.concatenate([go(batch) for batch in np.array_split(weights,100)])
        val=go(np.ones((1,J)))[0]
        results[method]=val,sim
        orig,raw=results['unadjusted']
        for k,v,z in [('W',val,sim),('signed_change',val-orig,sim-raw),('drop_abs',abs(orig)-abs(val),abs(raw)-abs(sim))]:
            ok=np.isfinite(z)
            interval=np.nanpercentile(z,[2.5,97.5])
            rows.append(dict(method=method,quantity=k,observed=v,supported=sum(ok),draws=draws,low=interval[0],high=interval[1],sd=np.nanstd(z,ddof=1),fraction_positive=np.mean(z[ok]>0)))
    return dump(rows,out/'paired_resamples.csv')
def permutation(x,y):
    # Same paired and global comparison using centred covariance as a statistic.
    w=W(cell(x,y));s=score(x)
    t=score(x,-1);n=len(x)
    rng=np.random.default_rng(92716)
    rows=[];draws=999999
    for name,u in [('previous',s),('next',t)]:
        for b in [22,11,2]:
            U=(u.reshape(-1,b)-u.reshape(-1,b).mean(axis=1,keepdims=True)).ravel()
            V=(w.reshape(-1,b)-w.reshape(-1,b).mean(axis=1,keepdims=True)).ravel()
            obs=U@V
            if b==2:
                temp=(U*V).reshape(-1,2).sum(1)
                signs=1-2*((np.arange(2**len(temp))[:,None]>>np.arange(len(temp)))%2)
                ref=signs@temp;exceed=sum(abs(ref)>=abs(obs)-1e-9)
                prob=exceed/len(ref);n0=len(ref)
            else:
                exceed=0
                for i in range(0,draws,5000):
                    k=min(5000,draws-i)
                    reference=rng.permuted(np.broadcast_to(V.reshape(-1,b),(k,n//b,b)),axis=-1)
                    val=reference.reshape(k,n)@U
                    exceed+=np.count_nonzero(abs(val)>=abs(obs)-1e-9)
                prob=(1+exceed)/(1+draws);n0=draws
            rows.append(dict(variable=name,block=b,centred_r=corr(U,V),ge=exceed,draws=n0,two_sided=prob))
    return dump(rows,out/'score_tests.csv')
if __name__=='__main__':
    x,y=q81()
    print(whole_job(x,y).round(5).to_string(index=False))
    print(permutation(x,y).to_string(index=False))
