"""Read transition arrays from the accompanying eye archive decoder."""
import sys,numpy as np,pandas as pd
from pathlib import Path
from scipy.ndimage import uniform_filter1d
root=Path(__file__).resolve().parent
def make(p):
    z=np.load(p)
    t=z['t_ms']
    assert np.array_equal(t,np.arange(-250,5150,2))
    l,r=z['validL'],z['validR']
    x=z['diam_L'].astype('float64');y=z['diam_R'].astype('float64')
    v=np.where((r&l)[:,None],.5*(x+y),np.where(l[:,None],x,y))
    valid=l|r
    assert np.isfinite(v[valid]).all()
    ids=['unit','session','prior','final']
    d=pd.DataFrame({k:z[k] for k in ids})[valid]
    curves=[];info=[];bases=[]
    for key,g in d.groupby(ids):
        info.append([*key,len(g)])
        curves.append(uniform_filter1d(np.median(v[g.index],0),25,mode='nearest'))
    for key,g in d.groupby(ids[:3]):
        bases.append([*key,len(g),np.median(v[g.index][:,(t>=-200)&(t<0)])])
    pd.DataFrame(info,columns=ids+['n']).to_csv(root/'index.csv',index=False)
    pd.DataFrame(bases,columns=ids[:3]+['n','base']).to_csv(root/'baselines.csv',index=False)
    np.savez_compressed(root/'medians.npz',v=np.array(curves),t=t)
    print(len(d),len(curves),len(bases))
if __name__=='__main__':make(sys.argv[1])
