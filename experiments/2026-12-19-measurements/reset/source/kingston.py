"""Transfer between campaigns. Gain units are millionths of Brier loss."""
from score import *
def broken(a):
    # Conditional expectation of jointly positive counts under M-Y permutation
    # within this job, preparation and physical qubit, keeping H,Y and H,M fixed.
    v=[]
    for k in (0,2):
        p=sum(a[k+4:k+6])/sum(a[k:k+2])
        v.extend([n*p for n in a[k:k+2]])
    return a[:4]+tuple(v)
def run():
    rows=records('kingston_counts.csv')
    data={}
    for r in rows:
        k=tuple(int(r[a]) for a in ['campaign','job','qubit'])+(float(r['cut']),)
        v=num(r)
        if k in data or sum(v[:2])!=1024 or sum(v[2:4])!=1024:raise ValueError(k)
        data[k]=v
    assert len(data)==720
    detail=[];folds=[];summary=[];cells=[]
    for cut,c in product((.5,.45,.55),(0,1)):
        pooled=defaultdict(list)
        for q in [48,49,50]:
            a=add(data[c,j,q,cut] for j in range(40))
            test=[data[1-c,j,q,cut] for j in range(40)]
            b=add(test)
            p,choice=forecasts(a)
            conf=dict(train=c,cut=cut,qubit=q)
            d=scores(p,b)
            for i in range(4):
                cells.append(dict(**conf,hm=format(i,'02b'),train_n=a[i],train_y=a[i+4],test_n=b[i],test_y=b[i+4],train_rate=p['full'][i],test_rate=b[4+i]/b[i] if b[i] else '',prediction=p['code'][i]))
            for j,t in enumerate(test):
                pred=scores(p,t);shuf=scores(p,broken(t))
                pooled[j].append({**pred,**{'broken_'+x:shuf[x] for x in ['code_vs_single','full_vs_single','code_vs_H','full_vs_H']}})
            agg=add([broken(t) for t in test])
            shuf=scores(p,agg)
            detail.append({**conf,**choice,**d,**{'broken_'+x:shuf[x] for x in ['code_vs_single','full_vs_single','code_vs_H','full_vs_H']}})
        out=[]
        for j,v in pooled.items():
            out.append(dict(train=c,cut=cut,test_job=j,**{k:mean(r[k] for r in v) for k in v[0]}))
        folds.extend(out)
        arr=[x['code_vs_single'] for x in out]
        summary.append(dict(train=c,cut=cut,positive=sum(x>1e-8 for x in arr),negative=sum(x< -1e-8 for x in arr),sd=stdev(arr),minimum=min(arr),maximum=max(arr),**{k:mean(r[k] for r in out) for k in pooled[0][0]}))
        assert abs(mean(x['code_vs_single'] for x in detail[-3:])-mean(arr))<1e-7
    for name,r in [('cells',cells),('detail',detail),('jobs',folds),('summary',summary)]:save('kingston_'+name+'.csv',r)
    for row in detail[:3]+summary:
        print(' '.join(f'{k}={row[k]:.3f}' if isinstance(row[k],float) else f'{k}={row[k]}' for k in 'train cut qubit mask baseline n_possible positive negative sd code_vs_single full_vs_single broken_code_vs_single code_vs_H code_vs_M'.split() if k in row))
if __name__=='__main__':run()
