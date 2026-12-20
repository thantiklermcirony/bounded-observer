"""Post hoc measurement checks. Exact baseline arithmetic in verify.py."""
from pathlib import Path
import pandas as pd,numpy as np
root=Path(__file__).resolve().parent
def run():
    a=pd.read_csv(root/'matched_response.csv')
    w=pd.read_csv(root/'predictions.csv')
    terms=[];lev=[]
    for name,z in w.groupby('group'):
        m=(z.clover+z.grass)/2-z.candidate_mid
        e=(z.gap-z.candidate_gap)/2
        old=z.gap/2
        assert np.allclose(m.abs().combine(e.abs(),max),z.candidate_error)
        assert np.allclose(m.abs().combine(old.abs(),max),z.baseline_error)
        def avg(x):return x.groupby(z.year).mean().mean()
        delta=z.candidate_error-z.baseline_error
        dy=delta.groupby(z.year).mean()
        terms.append(dict(group=name,n=len(z),wins=sum(delta<-1e-10),ties=sum(abs(delta)<1e-10),losses=sum(delta>1e-10),win_years=sum(dy<-1e-10),tie_years=sum(abs(dy)<1e-10),loss_years=sum(dy>1e-10),masked=sum((abs(m)>=abs(e)-1e-10)&(abs(m)>=abs(old)-1e-10)),base_mse=avg(m*m+old*old),full_mse=avg(m*m+e*e),mid_share=avg(m*m)/avg(m*m+old*old),gap_mse_gain=100*(1-avg(e*e)/avg(old*old)),yield_mse_gain=100*(1-avg(m*m+e*e)/avg(m*m+old*old))))
        g=a[a.group==name]
        for tag in ['zero','high']:
            s=g[tag]
            paired=g.pivot(index='year',columns='fym',values=tag).dropna()
            def mean(q):return q.groupby(g.year).mean().mean()
            E=mean(s);A=mean(abs(s));p=mean(s.clip(lower=0));n=mean((-s).clip(lower=0))
            assert np.isclose(A-abs(E),2*min(p,n))
            lev.append(dict(group=name,level=tag,n=len(s),signed=E,absolute=A,positive=sum(s>1e-10),negative=sum(s<-1e-10),cancellation=A-abs(E),years_with_both_fym=len(paired),same_sign_in_both_fym=sum(paired['fym']*paired['none']>1e-10)))
    d=pd.DataFrame(terms);d.to_csv(root/'masking.csv',index=False);print(d.round(4).to_string(index=False))
    q=pd.DataFrame(lev);q.to_csv(root/'cancellation.csv',index=False);print(q.round(4).to_string(index=False))
    b=pd.read_csv(root/'broadbalk_yields.csv').query("target=='grain'")
    b=b[~b.year.isin([1915,1917,1918,1919])]
    print('Broadbalk outside specified mineral omissions',len(b)//4,100*(1-abs(b.actual-b.history).mean()/abs(b.actual-b.current).mean()))
if __name__=='__main__':run()
