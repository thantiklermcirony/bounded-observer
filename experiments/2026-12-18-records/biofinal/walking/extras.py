"""Follow-up only. Select hyperparameters in each person's past and check missing bins."""
from study import np,pd,block,forecast,linalg,cdist,Path,hashlib
def evaluate(a):
    t=a[:,0];x=a[:,1:]
    end=np.searchsorted(t,100*np.arange(1801))
    count=np.diff(end)
    data=block(x,end)
    T=data[:,0];scale=T[:100].mean()
    def ok(i):return i[(count[i+1]>0)&(count[i+10]>0)]
    def fit(split,last,specs=None,omit=False):
        i=ok(np.arange(120,split-10));j=ok(np.arange(split+20,last+1))
        if omit:
            keep=lambda q:q[(count[q[:,None]-np.arange(20)]>0).all(1)]
            i=keep(i);j=keep(j)
        r=np.r_[i,j];m=len(i)
        assert m>=50 and len(j)>=100 and last+10<1800
        assert i.max()+10<j.min()-19
        y=T[r[:,None]+np.array([1,10])]/scale
        target=y[m:];u=y[:m];mean=u.mean(0)
        p=max(range(3,9),key=lambda k:np.corrcoef(T[k:split],T[:split-k])[0,1])
        w=np.full(20,.25);w[[0,1,p-1]]=1
        at=end[r+1]-1
        def std(q):return (q-q[:m].mean(0))/q[:m].std(0).clip(1e-12)
        X=np.c_[w*std(T[r[:,None]-np.arange(20)]),std(x[at,0]),std(x[at,0]-x[at-2,0])]
        F=std(data[r,1]);L=std(data[r,2])
        if omit:
            perf=forecast(X,{'front':2*F},u,target)
            return len(i),len(j),perf
        def se(v):return 100*np.sum(abs(target-v),axis=0)
        out={'median':se(np.median(u,axis=0)),'persist':se(T[j,None]/scale)}
        S=np.square(X[:m]).sum()/m
        d=cdist(X,X[:m],metric='sqeuclidean')
        for name,feature in [('agg',None),('front',F),('side',L)]:
            for b in ([0] if name=='agg' else [.25,.5,1,2]):
                desc=f'{name}_{b}_'
                if specs is not None and not any(s.startswith(desc) for s in specs):continue
                D=d if feature is None else d+b*b*np.square(feature[:,None]-feature[None,:m])
                k=np.exp(-D/(2*S))
                e,Q=linalg.eigh(k[:m])
                v=k[m:]@Q;c=Q.T@(u-mean)
                for lam in [.01,.1,1,10]:
                    pred=mean+v@(c/(lam+e[:,None]))
                    out[desc+str(lam)]=se(pred)
        return len(j),out
    n,o=fit(500,689);m,p=fit(700,889)
    assert list(o)==list(p)
    menus={}
    for kind in ['aggregate','front','side']:
        allowed=[k for k in o if k.split('_')[0] in ('agg','median','persist',kind)]
        menus[kind]=[min(allowed,key=lambda s:o[s][i]+p[s][i]) for i in [0,1]]
    obs={z for pair in menus.values() for z in pair}|{'agg_0_0.01','front_2_0.01'}
    n,final=fit(900,1789,obs)
    ni,nj,clean=fit(900,1789,omit=True)
    rows=[]
    for k,h in enumerate([100,1000]):
        out=dict(horizon_ms=h,n=n,clean_fit=ni,clean_test=nj,median=final['median'][k]/n,
                 persist=final['persist'][k]/n,fixed=final['agg_0_0.01'][k]/n,
                 fixed_front=final['front_2_0.01'][k]/n,
                 clean=clean['base'][k],clean_front=clean['front'][k])
        for kind,choice in menus.items():
            s=choice[k]
            out[kind+'_model']=s;out[kind]=final[s][k]/n
        rows.append(out)
    return rows
def main():
    assert hashlib.sha256(Path('EXTRA.md').read_bytes()).hexdigest()==Path('EXTRA.sha256').read_text().split()[0]
    d=np.load('derived.npz',allow_pickle=False)
    items=[]
    for walk in d.files:
        for row in evaluate(d[walk]):items.append({'walk':walk,**row})
    a=pd.DataFrame(items)
    a.to_csv('extra_scores.csv',index=False)
    f=pd.read_csv('scores.csv').query('clock=="ms" and forecast=="edge" and delay_bins==0')
    idx=np.random.default_rng(18120).integers(0,30,(10000,30))
    results=[]
    for h in [100,1000]:
        q=a.query('horizon_ms==@h').set_index('walk').sort_index()
        raw=f.pivot(index='walk',columns=['filter','extra'],values=f'mae_{h}ms').sort_index()
        assert np.allclose(q.fixed,raw['released','base'],rtol=1e-9)
        assert np.allclose(q.fixed_front,raw['released','front'],rtol=1e-9)
        for ref,alt in [('median','aggregate'),('persist','aggregate'),('fixed','aggregate'),
                        ('aggregate','front'),('aggregate','side'),('clean','clean_front'),
                        ('fixed','two_way')]:
            y=q[ref].to_numpy()
            z=raw['two_way','base'].to_numpy() if alt=='two_way' else q[alt].to_numpy()
            lo,hi=np.quantile(100*(1-z[idx].mean(1)/y[idx].mean(1)),[.025,.975])
            results.append(dict(horizon_ms=h,reference=ref,alternative=alt,original=y.mean(),new=z.mean(),
                            gain_pct=100*(1-z.mean()/y.mean()),wins=sum(z<y),ties=sum(z==y),lo=lo,hi=hi))
        def gain(method):
            y=raw[method,'base'].to_numpy();z=raw[method,'front'].to_numpy()
            return (100*(1-z.mean()/y.mean()),100*(1-z[idx].mean(1)/y[idx].mean(1)))
        u,v=gain('two_way');w,x=gain('released')
        print('two-way minus released spatial gain in percentage points',h,u-w,np.quantile(v-x,[.025,.975]))
        for c in ['aggregate_model','front_model','side_model']:
            print(h,c,q[c].value_counts().to_dict())
    r=pd.DataFrame(results);r.to_csv('extra_comparisons.csv',index=False)
    print(r.round(3).to_string(index=False))
if __name__=='__main__':main()
