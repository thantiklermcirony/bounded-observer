"""First-order order score uses only the schedule and the known ideal matrix."""
from common import *
from scipy.stats import spearmanr
import itertools
out=Path(__file__).resolve().parent
def corr(x,y):
    z=x-x.mean();w=y-y.mean()
    return (z@w)/(np.linalg.norm(z)*np.linalg.norm(w))
def score(x,offset=1,levels=p):
    return np.round((np.roll(levels[x],offset,axis=1)*c[x]).mean(1)*20,12)
def fit(x,y):
    # Estimate the overall ideal contrast b and one shared carryover slope d.
    # Job-setting centring removes arbitrary within-job target baselines for d.
    h=np.roll(p[x],1,axis=1)
    idx=np.arange(len(x))[:,None],x
    hres=h-cell(x,h)[idx]
    yres=y-cell(x,y)[idx]
    d=(yres*hres).sum()/(hres**2).sum()
    b,a=np.polyfit(p,pool(x,y-d*(h-p.mean())),1)
    return a,b,d
def pred(x,a,b,d):
    h=np.roll(p[x],1,axis=1)
    m=a+b*p+d*(cell(x,h)-p.mean())
    assert m.min()>0 and m.max()<1
    return W(m),score(x)*1e5*b**3*d/16
def main():
    rows=[];byjob=[];variation=[];rep=[]
    for name,q,x,y in data():
        w=W(cell(x,y));s=score(x);n=len(x)
        F=score(x,-1);alt=score(x,levels=hi)
        rows.append(dict(collection=name,qubit=q,correlation=corr(w,s),next_corr=corr(w,F),threshold_corr=corr(w,alt),rank=spearmanr(s,w).statistic,sign_matches=sum(np.sign(s)==np.sign(w)),jobs=n))
        if (name,q)!=('Mar',81):continue
        for lag in [*range(-20,0),*range(1,21)]:
            u=score(x,lag)
            rep.append(dict(offset=lag,r=corr(u,w),rank=spearmanr(u,w).statistic))
        forecasts=np.zeros(n)
        for mode,ix in [('forward',np.arange(n)>=n//2),('reverse',np.arange(n)<n//2),('odd_test',np.arange(n)%2==1),('even_test',np.arange(n)%2==0)]:
            a,b,d=fit(x[~ix],y[~ix]);v,ap=pred(x[ix],a,b,d)
            if mode in ('forward','reverse'):forecasts[ix]=v
            variation.append(dict(mode=mode,a=a,b=b,d=d,scale=1e5*b**3*d/16,mae_zero=abs(w[ix]).mean(),mae=abs(w[ix]-v).mean(),mae_linear=abs(w[ix]-ap).mean(),r=corr(w[ix],s[ix]),r_next=corr(w[ix],F[ix]),signs=sum(s[ix]*w[ix]>0),n=sum(ix),max_remainder=abs(v-ap).max()))
        for j in range(n):
            byjob.append(dict(index=j,actual=w[j],schedule=s[j],following=F[j],bit=alt[j],prediction=forecasts[j],no_job=corr(np.delete(s,j),np.delete(w,j))))
        # Test only sensitivity to local matching. Pair adjacent jobs and permute within pairs.
        # For 11 pairs the null distribution of covariance over swaps is exactly enumerable.
        d1=(s[::2]-s[1::2])*(w[::2]-w[1::2])
        v=np.asarray(list(itertools.product([-1,1],repeat=len(d1))))@d1
        print('Within adjacent pair centred, +',sum(d1>0),'of',len(d1),'absolute ge',sum(abs(v)>=abs(d1.sum())-1e-8),'/',len(v))
        print('Diff score vs diff W',corr(np.diff(s),np.diff(w)), 'no two worst',corr(s[np.argsort(abs(w))[:-2]],w[np.argsort(abs(w))[:-2]]))
        print('ranges deleting 1 job',np.min([b['no_job'] for b in byjob]),np.max([b['no_job'] for b in byjob]))
        # Verify closed form against an exact determinant and independent row representation.
        a,b,d=fit(x,y)
        print('fitted abc',a,b,d,'scale',b**3*d*1e5/16)
        M=a+b*p+d*(cell(x,np.roll(p[x],1,axis=1))-p.mean())
        means=M.mean(0)
        print('schedule term',score(x).mean()*b**3*d*1e5/16,'exact',W(means),'prediction after shift',W(means+.01))
        assert np.allclose(W(M),1e5*np.linalg.det(np.concatenate((M.reshape(n,4,5),np.ones((n,1,5))),axis=1)))
    df=dump(rows,out/'geometry_scan.csv')
    print(df.reindex(df.correlation.abs().sort_values(ascending=False).index).head(5).round(5).to_string(index=False))
    t=dump(rep,out/'geometry_offsets.csv')
    print(t.loc[t.r.abs().nlargest(4).index].to_string(index=False))
    print(dump(variation,out/'geometry_split.csv').round(5).to_string(index=False))
    print(dump(byjob,out/'geometry_jobs.csv').round(4).to_string(index=False))
if __name__=='__main__':main()
