"""Create only walking-derived summary signals, duration from start and quality counts."""
import csv,hashlib
from pathlib import Path
import numpy as np
import pandas as pd
import sys
def build(raw):
    raw=Path(raw)
    z={}; rows=[]
    for j in range(1,31):
        f=raw/f'subject_{j}.csv'
        d=pd.read_csv(f)
        assert list(d)==['time']+[f'insole_{x}(p{k})' for x in ['l','r'] for k in range(1,9)]+['label']
        u=d.loc[d.label=='walk']
        assert np.all(np.diff(u.index)==1)
        # Work in milliseconds from first walking sample, keeping decimal ties.
        t=u.time.to_numpy();t=t-t[0]
        assert np.all(np.diff(t)>=0) and t[-1]>=180000 and len(t)>9000
        n=max(9000,np.searchsorted(t,180000))
        t=t[:n]
        w=u.iloc[:n,1:-1].to_numpy()
        assert np.isfinite(w).all() and np.max(w)<1e8
        W=w.reshape(-1,2,8)
        T=W.sum((1,2))
        F=W[:,:,:4].sum((1,2))
        L=np.abs(np.diff(W.sum(2),axis=1).ravel())
        # A common scale estimated from first five seconds removes original units.
        q=T[:200].mean()
        assert q>0
        a=np.column_stack((t,T/q,F/q,L/q))
        key=f'W{j:02}'
        z[key]=a
        rows.append(dict(walk=key,source=f.name,sha256=hashlib.sha256(f.read_bytes()).hexdigest(),
                         walk_rows=len(u),kept=n,derived_sha256=hashlib.sha256(a.tobytes()).hexdigest()))
    with open('sources.csv','w') as f:
        cw=csv.DictWriter(f,fieldnames=rows[0]);cw.writeheader();cw.writerows(rows)
    np.savez_compressed('derived.npz',**z)
if __name__=='__main__':build(sys.argv[1] if len(sys.argv)>1 else 'raw')
