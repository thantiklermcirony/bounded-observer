"""Exploratory follow-ups to precision.py. Same inputs, no fitted parameters."""
from precision import *
def delete_many():
    rows=[]
    for k in range(1,6):
        inds=np.array(list(itertools.combinations(range(J),k)))
        weights=np.ones((len(inds),J))
        weights[np.arange(len(inds))[:,None],inds]=0
        v=stat(weights)
        s=v[:,6]
        m=s.argmin()
        rows.append(dict(removed=k,total=len(inds),worse=(s<0).sum(),min_decrease=s.min(),max_decrease=s.max(),
                         omitted_at_min=' '.join(map(str,inds[m])),raw_at_min=v[m,0],prior_at_min=v[m,1]))
    save('delete_many',rows)
def missing():
    assert np.array_equal(np.argwhere(N==0),np.array([[13,0,7,0]]))
    def fill(b):
        t=np.divide(Z,N*S,out=np.full_like(Z,b,dtype=float),where=N!=0).mean(-1)
        a=np.concatenate((rawjob[:,None],t),axis=1)
        v=W(a)
        return np.array([b,v[13,1],W(a.mean(0))[1],v[:,1].mean(),abs(v[:,1]).mean(),v[:,1].std(ddof=1)])
    bounds=[]
    t=Z[complete,0,7,0]/(N[complete,0,7,0]*S)
    for label,b in [('zero',0.),('one',1.),('elsewhere_min',t.min()),('elsewhere_max',t.max()),('elsewhere_mean',t.mean())]:
        bounds.append(dict(fill=label,**dict(zip(['missing_P0','job13','W_mean_table','mean_W','mean_abs_W','sd_W'],fill(b)))))
    save('missing',bounds)
    v0,v1=fill(0)[2],fill(1)[2]
    print('Missing P0, W of mean table intercept, slope, benefit interval for fill',v0,v1-v0,(obs[0]-v0)/(v1-v0),(-obs[0]-v0)/(v1-v0))
def variable():
    v=(Z[complete]/N[complete]).mean(-1)/S
    a=np.concatenate((rawjob[complete,None],v),axis=1)
    t=W(a)
    pp=p[complete]
    xx=x[complete]
    # Fixed-design independent-shot linearised variance within each job.
    g=np.zeros_like(a)
    for i in range(20):
        u=a.copy()
        u[:,:,i]+=1
        g[:,:,i]=W(u)-t
    idx=np.arange(len(a))[:,None]
    d=[g[:,0][idx,xx]/10]
    for s,b in enumerate(hs):
        n=N[complete,s]
        d.append(g[:,s+1][idx,xx]/(2*n[idx,xx,b[complete].astype(int)]))
    vi=((pp*(1-pp)/(S-1))[:,None,:]*np.stack(d,axis=1)**2).sum(2)
    seed=81032032
    rng=np.random.default_rng(seed)
    jj=rng.integers(len(a),size=(100000,len(a)))
    w=np.bincount((jj+len(a)*np.arange(len(jj))[:,None]).ravel()).reshape(-1,len(a))/len(a)
    w=np.vstack([np.ones((1,len(a)))/len(a),w])
    M=w@t
    V=((w@(t**2)-M**2)*len(a)/(len(a)-1))
    metrics={'SD':np.sqrt(np.maximum(V,0)),'MAE_zero':w@abs(t),'RMS_zero':np.sqrt(w@(t**2)),
             'nominal_noise_SD':np.sqrt(w@vi),'job_variance_minus_nominal_noise_variance':V-w@vi}
    rows=[]
    for label,scores in metrics.items():
        contrasts2=np.column_stack([scores,scores[:,0]-scores[:,1],scores[:,2]-scores[:,1]])
        for tag,col in zip(['raw','prior','next','raw_minus_prior','next_minus_prior'],contrasts2.T):
            u=col[1:]
            q=np.quantile(u,[.025,.5,.975])
            rows.append(dict(metric=label,quantity=tag,estimate=col[0],se=u.std(ddof=1),q025=q[0],median=q[1],q975=q[2],positive=(u>0).mean()))
    save('variability',rows)
if __name__=='__main__':
    variable()
    missing()
    delete_many()
