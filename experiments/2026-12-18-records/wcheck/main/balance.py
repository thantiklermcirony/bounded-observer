"""All numbers are in 10^-5 units for W. Positive offset selects earlier positions."""
from common import *
out=Path(__file__).resolve().parent
def estimate(x,y,h,target):
    u=np.unique(h)
    xy=x*len(u)+np.searchsorted(u,h)
    n=np.bincount(xy.ravel(),minlength=20*len(u)).reshape(20,-1)
    sy=np.bincount(xy.ravel(),weights=y.ravel(),minlength=n.size).reshape(n.shape)
    assert np.array_equal(np.unique(target),u)
    f=np.unique(target,return_counts=True)[1]/len(target)
    return (sy/n)@f if n.min()>0 else None,n
def shifts(x,y):
    q=pool(x,y);h=np.roll(hi[x],1,axis=1)
    H=pool(x[h==1],y[h==1]);L=pool(x[h==0],y[h==0]);D=H-L;f=pool(x,h)
    m=(H+L)/2
    assert np.allclose(q,m+D*(f-.5))
    def C(a,b):
        # Shifts W(b)-W(a), exact quadrature of cubic-or-lower derivative.
        return (b-a)*sum(grad(a+t*(b-a)) for t in [.5-1/np.sqrt(12),.5+1/np.sqrt(12)])/2
    contrib=C(q,m);assert np.isclose(contrib.sum(),W(m)-W(q))
    return f,D,m,q,contrib
def adjust(x,y,h):
    # Leave-one-job-out slope, residualised within job and current setting.
    t=cell(x,y);m=cell(x,h);J=len(t)
    get=lambda a:a[np.arange(J)[:,None],x]
    r=h-get(m)
    a=cell(x,r*(y-get(t)));b=cell(x,r*r)
    slopes=(a.sum(0)-a)/(b.sum(0)-b)
    return (t-slopes*(m-h.mean())).mean(0)
def study():
    rows=[];tests=[];explain=[];offsets=[]
    for nm,q,x,y in data():
        f,D,m,t,con=shifts(x,y)
        raw=W(t);before=W(m);after=W(estimate(x,y,np.roll(hi[x],-1,axis=1),hi)[0])
        wcont=W(adjust(x,y,np.roll(p[x],1,axis=1)))
        rows.append(dict(collection=nm,qubit=q,raw=raw,balanced=before,control=after,continuous=wcont,raw_minus_balanced=raw-before,drop_abs=abs(raw)-abs(before),drop_control=abs(raw)-abs(after),mean_d=D.mean(),min_d=D.min(),max_d=D.max(),min_f=f.min(),max_f=f.max(),common_only=W(t-(f-.5)*D.mean())))
        if nm!='Mar' or q!=81:continue
        for s in range(20):
            explain.append(dict(setting=s,ideal=p[s],high_count=round(220*f[s]),low_count=round(220*(1-f[s])),high_share=f[s],p_low=m[s]-D[s]*.5,p_high=m[s]+D[s]*.5,gap=D[s],raw=t[s],balanced=m[s],cofactor_sign=c[s],contribution_to_W_change=con[s]))
        for k in [*range(-20,0),*range(1,21)]:
            pred=np.roll(hi[x],k,axis=1)
            u=W(estimate(x,y,pred,hi)[0])
            offsets.append(dict(prior=k,balanced=u,signed_change=u-raw,abs_change=abs(u-raw)))
        for ix,who in [(slice(None),'all'),(slice(None,11),'first'),(slice(11,None),'last')]:
            X=x[ix];Y=y[ix]
            for lag in [1,-1]:
                for mode,score in [('bit',hi),('ties_high',(p>=.5)*1.),('six_levels',p),('all_labels',np.arange(20))]:
                    for name,bound in [('loop',slice(None)),('no_wrap',slice(1,None) if lag==1 else slice(None,-1)),('interior',slice(1,-1))]:
                        xx=X[:,bound];yy=Y[:,bound]
                        u,n=estimate(xx,yy,np.roll(score[X],lag,1)[:,bound],score)
                        tests.append(dict(subset=who,lag=lag,method=mode,edges=name,minimum_n=n.min(),empty=int((n==0).sum()),raw=W(pool(xx,yy)),adjusted=W(u) if u is not None else np.nan))
                for mode,score in [('loo_bit',hi),('loo_continuous',p)]:
                    u=adjust(X,Y,np.roll(score[X],lag,1))
                    tests.append(dict(subset=who,lag=lag,method=mode,edges='loop',minimum_n=None,empty=None,raw=W(pool(X,Y)),adjusted=W(u)))
        print('q81 raw, balanced, after low, after high, gain',raw,before,W(m-.5*D),W(m+.5*D),1-abs(before/raw))
        print('W change if all shifts equal; W when subtracting mean prior offset',W(m+(f-.5)*D.mean())-W(m),W(t-(f-.5)*D.mean()))
        print('Average effect, min, max, mix range',D.mean(),D.min(),D.max(),f.min(),f.max())
        print('Decomposition exact full shift',con.sum(),'components first-order vs remainder',grad(m)@(m-t),con.sum()-grad(m)@(m-t))
    dump(explain,out/'target_breakdown.csv');d=dump(rows,out/'all_qubits.csv')
    print(d.groupby('collection').agg(n=('raw','size'),improved=('drop_abs',lambda u:sum(u>0)),median_change=('drop_abs','median'),total=('drop_abs','sum')))
    print('exclude 81',d[d.qubit!=81].drop_abs.describe())
    print('top shift',d.iloc[np.abs(d.raw_minus_balanced).argsort().iloc[-4:]][['collection','qubit','raw','balanced','raw_minus_balanced']])
    t=dump(tests,out/'variants.csv');print(t.query("subset=='all' and lag==1").to_string(index=False))
    print(t.query("subset!='all' and lag==1 and edges=='loop'").to_string(index=False))
    print(dump(offsets,out/'placebos.csv').nlargest(3,'abs_change'))
if __name__=='__main__':study()
