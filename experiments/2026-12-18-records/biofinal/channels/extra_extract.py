"""Optionally rederive dimensionless summaries. Do not reinterpret source units."""
from pathlib import Path
import numpy as np,pandas as pd,sys,h5py,hashlib
root=Path(__file__).resolve().parent
def measure(folder):
    m=root.parent/'voltage'
    d=pd.read_csv(m/'screen.csv').merge(pd.read_csv(m/'manifest.csv'))
    rows=[]
    for r in d[d.result=='unit_mismatch'].itertuples():
        f=folder/(r.file[1:]+'.nwb')
        assert hashlib.sha256(f.read_bytes()).hexdigest()==r.sha256
        with h5py.File(f) as h:
            a={v.attrs['sweep_number']:v for v in h['acquisition'].values()}
            moves=[]
            for u in h['stimulus/presentation'].values():
                k=u.attrs['sweep_number'];v=a[k]
                assert (u['data'].attrs['unit'],v['data'].attrs['unit'])==('volts','volts')
                assert (u['data'].attrs['conversion'],v['data'].attrs['conversion'])==(.001,1e-12)
                fs=u['starting_time'].attrs['rate']
                assert fs==v['starting_time'].attrs['rate']==20000 and u['starting_time'][()]==v['starting_time'][()]
                x=u['data'][:].astype(float)
                assert len(x)==len(v['data'])
                lo,hi=np.argmin(np.diff(x))+1,np.argmax(np.diff(x))+1
                if lo<400 or hi-lo<6000 or hi+4400>len(x):continue
                pre=x[lo-400:lo];on=x[lo+400:hi-400];post=x[hi:hi+4000]
                amp=np.median(pre)-np.median(on)
                if amp<=5 or amp<10*max(np.std(pre),np.std(on)) or abs(np.median(post)-np.median(pre))>.05*amp:continue
                moves.append((-amp,k,lo,hi))
            chosen=[]
            for item in sorted(moves):
                if all(item[0]-prev[0]>5 for prev in chosen):chosen.append(item)
                if len(chosen)==3:break
            assert len(chosen)==3
            q=[];scale=[]
            for _,k,lo,hi in chosen:
                y=a[k]['data'][:].astype(float)
                b=np.median(y[lo-400:lo])
                scale.append(abs(b-np.median(y[hi-400:hi])))
                q.append(b-y[hi+200:hi+4000].reshape(38,100).mean(1))
            z=np.array(q)/np.median(scale)
            assert np.isfinite(z).all() and np.median(scale)>0
            for i,line in enumerate(z):rows.append([r.file,i,chosen[i][1],*line])
    assert len(rows)==90
    pd.DataFrame(rows,columns=['file','rank','sweep',*[f't{x}' for x in range(10,200,5)]]).to_csv(root/'scale_free.csv',index=False)
if __name__=='__main__':measure(Path(sys.argv[1]))
