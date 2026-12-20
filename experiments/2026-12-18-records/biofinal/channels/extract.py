"""Derive current means from pinned source files. Original BSD licence enclosed."""
from pathlib import Path
from zipfile import ZipFile
import numpy as np,pandas as pd,sys,io,hashlib
root=Path(__file__).resolve().parent
rev='bb4cc2cde86eabeaeaf3ffea1b61a1b75cb3fc2c'
def extract(file):
    z=ZipFile(file)
    base='FourWaysOfFitting-'+rev+'/'
    out=[];checks=[]
    for p in range(1,5):
        for c in range(1,10):
            stem=next(i for i in z.namelist() if i.startswith(base+'data/traditional-data/pr'+str(p)+'-') and i.endswith(f'-cell-{c}.csv'))
            data=z.read(stem)
            checks.append((stem[len(base):],hashlib.sha256(data).hexdigest()))
            raw=pd.read_csv(io.BytesIO(data),float_precision='round_trip')
            t,y,v=raw[['time','current','voltage']].to_numpy().T
            w=(v==-120)
            trans=np.flatnonzero(np.diff(np.r_[False,w,False].astype(int)))
            assert np.isfinite(y).all() and np.max(abs(np.diff(t)-.1))<1e-6
            i=0
            for start,end in trans.reshape(-1,2):
                if end-start<5000:continue
                i+=1
                b=(-y[start:start+2000]).reshape(-1,50).mean(1)
                assert len(b)==40
                out.append([c,p,i,round(t[start],3),v[start-1],(end-start)/10,*np.rint(1e6*b).astype(int)])
            print(p,c,i,flush=True)
    pd.DataFrame(out,columns=['cell','protocol','sweep','start_ms','before_mV','duration_ms']+[f'y{k}' for k in range(0,200,5)]).to_csv(root/'currents.csv',index=False)
    pd.DataFrame(checks,columns=['path','sha256']).to_csv(root/'sources.csv',index=False)
if __name__=='__main__':extract(sys.argv[1])
