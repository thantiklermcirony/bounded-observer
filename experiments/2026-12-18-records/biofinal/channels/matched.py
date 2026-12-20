"""Follow-up control for raw sample budget. Two choices of interleaved phase."""
from pathlib import Path
import pandas as pd,numpy as np,sys,hashlib,io,zipfile
from external_test import root,train
def extract(zpath):
    rows=[]
    d=pd.read_csv(root/'currents.csv')
    with zipfile.ZipFile(zpath) as z:
        for rec in pd.read_csv(root/'sources.csv').itertuples():
            f=next(k for k in z.namelist() if k.endswith('/'+rec.path))
            raw=z.read(f)
            assert hashlib.sha256(raw).hexdigest()==rec.sha256
            u=pd.read_csv(io.BytesIO(raw),usecols=['current'],float_precision='round_trip').current.to_numpy()
            cell=int(f[-5]);prot=int(f.split('/')[-1][2])
            for r in d[(d.cell==cell)&(d.protocol==prot)].itertuples():
                y=-1000*u[int(round(10*r.start_ms)):]
                g=np.r_[y[400:450],y[550:600]].reshape(2,25,2).mean(1)
                assert abs(g[0].mean()-r.y40/1000)<.000501 and abs(g[1].mean()-r.y55/1000)<.000501
                rows.append([cell,prot,r.sweep,*g.flatten()])
    pd.DataFrame(rows,columns=['cell','protocol','sweep','early0','early1','late0','late1']).to_csv(root/'half.csv',index=False)
def run():
    d=pd.read_csv(root/'currents.csv').merge(pd.read_csv(root/'half.csv'),validate='one_to_one')
    assert len(d)==327
    x=d.loc[:,'y10':'y195'].values/1000
    r=[]
    for i,g in d.groupby('cell'):
        for j,b in g.groupby('protocol'):
            mask=(d.cell!=i)&(d.protocol!=j)
            m=train(x[mask])
            err=lambda A:abs(A-x[b.index,10:]).mean()
            v=[err(x[b.index,9:10]@m['last'])]
            for k in [0,1]:
                y=x.copy();y[:,[6,9]]=d[['early'+str(k),'late'+str(k)]].values
                v.append(err(y[b.index][:,[6,9]]@train(y[mask])['pair']))
            r.append([i,j,*v])
    df=pd.DataFrame(r,columns=['cell','protocol','last','even_pair','odd_pair']);df.to_csv(root/'matched.csv',index=False)
    a=df.groupby('cell').mean()
    print(a.mean(),(a.even_pair<a['last']).sum(),(a.odd_pair<a['last']).sum())
if __name__=='__main__':
    if len(sys.argv)>1:extract(sys.argv[1])
    run()
