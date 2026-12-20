"""Leave each job intact. Fit additive history features within current setting, per qubit."""
from forecast import np,p1,write,get,NAMES
def solve(x,y,kind,offsets):
    J,K,Q=x.shape
    # Common interior rows for ALL models incl 3 lags and 3 leads.
    idx=slice(3,-3)
    cur=x[:,idx];z=y[:,idx]
    pred=np.zeros_like(z)
    for q in range(Q):
        c=cur[:,:,q];t=z[:,:,q]
        def centred(a):
            count=np.bincount(c[:J//2].ravel(),minlength=20)
            assert count.min()>0
            means=np.bincount(c[:J//2].ravel(),weights=a[:J//2].ravel(),minlength=20)/count
            return a-means[c]
        features=[]
        for l in offsets:
            prev=p1[np.roll(x[:,:,q],l,axis=1)[:,idx]]
            d=centred((prev>.5).astype(float) if kind=='bit' else prev)
            if kind in ['one','two']:features.append(d)
            if kind in ['flip','two']:features.append(d*(1-2*p1[c]))
            if kind in ['free','bit']:features.extend([d*(c==i) for i in range(20)])
        residual=centred(t)
        guess=t-residual
        if features:
            F=np.stack(features,axis=-1)
            coef=np.linalg.lstsq(F[:J//2].reshape(-1,len(features)),residual[:J//2].ravel(),rcond=None)[0]
            guess+=F@coef
        pred[:,:,q]=np.clip(guess,0,1)
    return ((pred-z)**2)[J//2:]*1e6
def main():
    rows=[]
    for name,(x,y,qs) in get().items():
        if name not in NAMES:continue
        base=solve(x,y,'base',[])
        for form in ['bit','flip','one','two','free']:
            for lag in [(1,),(-1,),(1,2),(1,-1),(1,2,3),(1,2,-1)]:
                u=base-solve(x,y,form,lag)
                for j,g in enumerate(u):
                    rows.append(dict(collection=name,form=form,lag='_'.join(map(str,lag)),index=len(u)+j,gain=g.mean()))
    d=write(rows,'shape')
    v=d.pivot(index=['collection','index'],columns=['form','lag'],values='gain')
    a=[]
    for f,l in v.columns:
        h=v[f,l]
        delta=h-v[f,'1']
        adv=h-v['bit','1']
        a.append(dict(form=f,lag=l,score=h.mean(),wins=sum(h>0),over_bit=adv.mean(),beats_bit=sum(adv>1e-8),added=delta.mean(),beats_first=sum(delta>1e-8),**h.groupby('collection').mean().to_dict()))
    print(write(a,'shape_summary').round(4).to_string(index=False))
    for form in ['two','free']:
        w=v[form,'1_2']-v[form,'1']
        print(form,w.groupby('collection').agg(['mean','size',lambda u:sum(u>0)]))
if __name__=='__main__':main()
