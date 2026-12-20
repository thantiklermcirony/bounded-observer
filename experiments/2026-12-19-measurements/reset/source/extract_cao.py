"""Extract only aggregate counts from Cao et al., doi:10.5281/zenodo.22719098.
Usage: python extract_cao.py path-to-upload/data
"""
from pathlib import Path
import sys,csv,hashlib
import numpy as np
fields='device snapshot channel orientation features half n00 n01 n10 n11 y00 y01 y10 y11'.split()
def counts(h,m,y):
    ix=h.astype(int)*2+m.astype(int)
    return [*np.bincount(ix,minlength=4),*np.bincount(ix[y],minlength=4)]
def write(name,fields,data):
    with open(name,'w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(fields)
        w.writerows(data)
if __name__=='__main__':
    assert __debug__
    files=sorted(Path(sys.argv[1]).glob('adaptive_reset_all_q*_runs_20000_rounds_20*.npz'))
    if len(files)!=6:raise ValueError('Require the six 20000-run files')
    rows=[];checks=[]
    for file in files:
        with np.load(file,allow_pickle=False) as data:
            x,t=data['I_arr'],data['t_m_arr']
            g,f,e=map(float,[data['IQge_ground_mu'],data['IQge_t_single'],data['IQge_excited_mu']])
            if not(g<f<e and x.shape==t.shape==(20000,20) and np.all(np.isfinite(x[:,:3])) and np.all(np.isfinite(t[:,:2]))):
                raise ValueError(file)
            q='Q'+str(int(data['qubit_number']))
            name=q+'-'+str(float(data['a']))
            label=x[:,:3]>f
            for method,pred in [('fixed',label[:,:2]),('pulse',x[:,:2]>t[:,:2])]:
                for b,sl in enumerate((slice(None,10000),slice(10000,None))):
                    rows.append(['Cao',name,q,'direct',method,b,*counts(pred[sl,0],pred[sl,1],label[sl,2])])
            checks.append([file.name,hashlib.sha256(file.read_bytes()).hexdigest(),name,g,f,e,len(x),int(label[:,2].sum())])
    assert len(set(r[1] for r in rows))==6
    write('cao_counts.csv',fields,rows)
    write('cao_sources.csv','filename sha256 collection ground_mean fixed_threshold excited_mean records third_positive'.split(),checks)
