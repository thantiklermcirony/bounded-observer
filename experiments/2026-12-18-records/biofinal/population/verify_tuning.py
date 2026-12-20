"""Check the nested tuning parameters via the loss at three fixed settings.
SPDX-License-Identifier: GPL-3.0-only
"""
from pathlib import Path
import numpy as np,pandas as pd
root=Path(__file__).resolve().parent
def run():
    data=pd.read_csv(root/'counts.csv',dtype={'location':str})
    coef=pd.read_csv(root/'parameters.csv',dtype={'location':str})
    reports=[]
    for key in ('Luquillo','Portal','PortalFuture'):
        sub=data[data.dataset==('Portal' if key=='PortalFuture' else key)].reset_index(drop=True)
        if key=='PortalFuture':sub=sub[sub.interval<2014]
        n,k,y,x=sub[['n','n1','y','y1']].to_numpy(float).T
        idx=sub.location.to_numpy()
        for outer in coef[coef.dataset.eq(key)].itertuples():
            losses=[]
            for inner in set(idx)-{outer.location}:
                take=(idx!=inner)&(idx!=outer.location)
                u=idx==inner
                pred=y[take].sum()/n[take].sum();f=x[take].sum()/k[take].sum();s=(y[take]-x[take]).sum()/(n[take]-k[take]).sum()
                grid=[]
                for w in (0,.5,1):
                    a=(1-w)*pred+w*f;b=(1-w)*pred+w*s
                    il=(x[u]*(1-a)**2+(k[u]-x[u])*a**2+(y[u]-x[u])*(1-b)**2+(n[u]-k[u]-y[u]+x[u])*b**2)/n[u]
                    cl=((y[u]-k[u]*a-(n[u]-k[u])*b)/n[u])**2
                    grid.append([np.mean(il),np.mean(cl)])
                losses.append(grid)
            L,M,H=np.mean(losses,axis=0)
            curvature=2*(H+L-2*M)
            linear=H-L-curvature
            chosen=np.clip(-linear/(2*curvature),0,1)
            reports.append(np.abs(chosen-[outer.lambda_i,outer.lambda_c]))
    print('Primary and time-holdout folds checked',len(reports),'max discrepancy',np.max(reports))
    assert np.max(reports)<1e-10
if __name__=='__main__':run()
