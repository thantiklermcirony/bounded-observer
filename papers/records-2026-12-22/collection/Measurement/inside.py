"""Read only three charge counts at each center. No tilt or scattering formula in reconstruction."""
import math
from collections import Counter
import numpy as np
import interval,origin
from analyze import read,stats
import simulate,dilate

def one(row,cut):
    q=row[0][4]
    totals=Counter()
    for block in row[2][cut]:
        totals.update(dict(block))
    a,b,c=(totals[i] for i in (q-1,q,q+1))
    return (math.log(a*c/b**2) if min(a,b,c)>0 else float("nan"),min(a,b,c))
def summarize(x):
    x=np.array(x)
    return x.mean(),x.std(ddof=1)/np.sqrt(len(x))
def recover(y):
    # y has one row per q=0,...,16 and one column per independent replica.
    out=-(y[0]/2+y[1:16].sum(0)+y[16]/2)
    # Independent reconstruction of all relative log weights by recurrence.
    f=[0*y[0],y[0]/2]
    for rho in y[1:]:
        f.append(2*f[-1]-f[-2]+rho)
    assert np.allclose(out,(f[15]-f[17])/2,equal_nan=True)
    return out
def pooled(data,more):
    counts=[]
    for row in data:
        q=row[0][4]
        c=Counter()
        for block in row[2]:c.update(dict(block))
        counts.append([c[i] for i in (q-1,q,q+1)])
    z=np.array(counts,dtype=float).reshape(2,17,6,3)
    def calc(v):
        a,b,c=v.T
        assert min(a)>0 and min(b)>0 and min(c)>0
        return np.log(a*c/(b*b))
    # Each center uses one common tilt. Pool counts only within that center.
    for name in ['original','follow_up']:
        if name=='follow_up':
            for i,row in enumerate(more):
                c=Counter()
                for block in row[2]:c.update(dict(block))
                z[i//6,0,i%6]=[c[k] for k in (-1,0,1)]
        vals=[];errors=[]
        for grid in z:
            allcounts=grid.sum(axis=1)
            rho=calc(allcounts)
            partial=np.array([calc(allcounts-grid[:,i]) for i in range(6)])
            # Delete one stream per center. Different centers have separate seeds.
            variance=(5./6)*np.sum((partial-partial.mean(axis=0))**2,axis=0)
            w=np.ones(17);w[[0,-1]]=.5
            raw=-rho@w
            corrected=-(6*rho-5*partial.mean(0))@w
            vals.append((raw,corrected))
            errors.append(np.sqrt(variance@(w*w)))
        print("pooled",name,"B63 bias_corrected se B126 bias_corrected se change bias_corrected se")
        print(*[f"{v:.6f}" for v in (*vals[0],errors[0],*vals[1],errors[1],
                    *(np.array(vals[1])-vals[0]),np.hypot(*errors))])

def check():
    data=read("interval.txt",interval.tasks())
    more=read("origin.txt",origin.tasks())
    pooled(data,more)
    costs=[]
    single=[]
    for r in data:
        if r[0][4]==0:
            a,b=one(r,slice(None))
            single.append(b)
    print("initial q=0 minimum of three counts by stream",*single)
    print("initial undefined rows",sum(v==0 for v in single))
    print("original streams retained. In full reconstruction use independent follow-up at both origins.")
    for cut in [slice(None),slice(0,2),slice(2,None)]:
        rats=np.array([one(r,cut) for r in data]).reshape(2,17,6,2)
        assert np.isfinite(rats[:,1:,:,0]).all()
        without=[recover(np.vstack([np.zeros(6),g[1:,:,0]])) for g in rats]
        if cut==slice(None):
            print("slope change B16 minus B0.5 (one-unit 0 to 1 cost), se, doubled change, se, difference, se")
            print(*[f'{x:.6f}' for v in (*without,without[1]-without[0]) for x in summarize(v)])
            print("same result after adding a different arbitrary log tilt at every center")
            for r in data:
                q=r[0][4]
                if q==0:continue
                c=Counter()
                for b in r[2]:c.update(dict(b))
                h=(r[0][-1]%17-8)*.11
                lo,mid,hi=[c[i]*math.exp(1.3+h*i) for i in [q-1,q,q+1]]
                assert abs(math.log(lo*hi/(mid*mid))-one(r,cut)[0])<1e-12
        rats[:,0]=np.array([one(r,cut) for r in more]).reshape(2,6,2)
        if cut==slice(None):
            assert np.isfinite(rats).all()
            print("width Q mean_log_odds se min_count")
            for M,g in zip([63,126],rats):
                for q,v in enumerate(g):
                    print(M,q,*[f'{x:.6f}' for x in summarize(v[:,0])],int(min(v[:,1])))
        if cut==slice(None):
            print("zero-total (16,-16) vs (0,0) inferred mean log10 odds, se")
            for g in rats:
                ratio=2*(8*g[0,:,0]+sum((16-i)*g[i,:,0] for i in range(1,16)))/np.log(10)
                print(*[f"{v:.6f}" for v in summarize(ratio)])
        x,y=[recover(g[:,:,0]) for g in rats]
        # Sampling error by independent replica bundles, preserving whole streams.
        costs.append([*summarize(x),*summarize(y),*summarize(y-x)])
    print("sample B63 se B126 se difference se")
    for label,row in zip(("all","first","second"),costs):
        print(label,*[f'{x:.6f}' for x in row])
    direct=[]
    for path,tasks,M in [('streams.txt',simulate.tasks,63),('dilate.txt',dilate.tasks,126)]:
        rows=[r for r in read(path,tasks()) if r[0][0]==M and r[0][4]==16]
        assert len(rows)==6
        direct.append(np.array(stats(rows)[:2])*rows[0][0][1]/rows[0][0][3])
    a,b=direct
    print('direct',*[f'{x:.6f}' for x in (*a,*b,b[0]-a[0],np.hypot(a[1],b[1]))])
    print("averaged_response se in mass units after ruler")
    print(*[f"{v*7.89/32:.6f}" for v in costs[0][-2:]])
if __name__=='__main__':check()
